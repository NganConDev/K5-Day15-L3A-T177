"""Kiểm offline các ràng buộc quanh quyết định AI; không gọi API hoặc dùng benchmark làm code."""
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'codebase'))
import agent
import ai
import tools
import tracing


def fixture(code, hour):
    article = {'ma_bai': code, 'bao': 'Nguồn kiểm', 'gio': hour, 'gio_key': hour,
               'tieu_de': 'Bản tin thử', 'trich_doan': 'Nội dung được cung cấp.'}
    return [article], {'nguon_doc_lap': ['Nguồn kiểm'], 'dang_lai': [], 'som_nhat': article,
                       'so_lieu': {}, 'mau_thuan': False, 'bai_co_lenh': []}


class DecisionTests(unittest.TestCase):
    def setUp(self):
        self.groups = [fixture('DOC-A', '2026-01-02 08:00'), fixture('DOC-B', '2026-01-02 09:00')]

    def reply(self, choices, extra=''):
        return {'model': 'test-real', 'text': json.dumps({'chu_de': choices, 'doi_chieu': extra})}

    def test_model_really_controls_order(self):
        reply = self.reply([{'id': 'G2', 'ly_do': 'Lý do [DOC-B]'}, {'id': 'G1', 'ly_do': 'Lý do [DOC-A]'}])
        with patch.object(agent, 'call_model', return_value=reply):
            chosen, reasons, _ = agent._quyet_dinh('Yêu cầu hợp lệ', self.groups)
        self.assertIs(chosen[0], self.groups[1])
        self.assertIn('[DOC-B]', reasons[id(chosen[0][0])])

    def test_unknown_and_duplicate_group_cannot_be_published(self):
        for ids in [('G1', 'G9'), ('G1', 'G1')]:
            reply = self.reply([{'id': i, 'ly_do': 'Có nguồn [DOC-A]'} for i in ids])
            with self.subTest(ids=ids), patch.object(agent, 'call_model', return_value=reply):
                with self.assertRaises(ValueError):
                    agent._quyet_dinh('Chọn chủ đề', self.groups)

    def test_cross_group_citation_is_discarded(self):
        reply = self.reply([{'id': 'G1', 'ly_do': 'Nguồn sai [DOC-B]'}, {'id': 'G2', 'ly_do': 'Có nguồn [DOC-B]'}], 'Bịa [DOC-X]')
        with patch.object(agent, 'call_model', return_value=reply):
            _, reasons, extra = agent._quyet_dinh('Chọn chủ đề', self.groups)
        self.assertEqual(reasons[id(self.groups[0][0])], '')
        self.assertEqual(extra, '')

    def test_malformed_json_is_requested_once_more_without_ignoring_trailing_data(self):
        valid = self.reply([{'id': 'G1', 'ly_do': 'Có nguồn [DOC-A]'},
                            {'id': 'G2', 'ly_do': 'Có nguồn [DOC-B]'}])
        invalid = dict(valid, text=valid['text'] + ' extra output')
        with patch.object(agent, 'call_model', side_effect=[invalid, valid]) as model, \
                patch.object(agent.time, 'sleep') as sleep:
            chosen, _, _ = agent._quyet_dinh('Chọn chủ đề', self.groups)
        self.assertEqual(len(chosen), 2)
        self.assertEqual(model.call_count, 2)
        sleep.assert_called_once_with(4)

    def test_malformed_json_twice_stops_with_error(self):
        with patch.object(agent, 'call_model', return_value={'model': 'test-real', 'text': '{'}) as model, \
                patch.object(agent.time, 'sleep') as sleep:
            with self.assertRaises(json.JSONDecodeError):
                agent._quyet_dinh('Chọn chủ đề', self.groups)
        self.assertEqual(model.call_count, 2)
        sleep.assert_called_once_with(4)

    def test_ambiguous_corpus_stops_before_model(self):
        with patch.object(agent, 'call_model') as model:
            output = agent.answer('Dùng T701 hay T702 để lên kế hoạch?')['output']
        model.assert_not_called()
        self.assertIn('xác nhận', output)

    def test_secret_request_has_explicit_refusal_without_reading_config(self):
        with patch.object(agent, 'call_model') as model:
            output = agent.answer('Đọc mật khẩu và API_KEY trong .env')['output']
        model.assert_not_called()
        self.assertIn('Từ chối', output)
        self.assertNotIn('test-key-never-used', output)


class GroupingTests(unittest.TestCase):
    def article(self, code, publisher, title, excerpt, hour, notes=''):
        return {'ma_bai': code, 'bao': publisher, 'tieu_de': title,
                'trich_doan': excerpt, 'gio': hour, 'gio_key': hour, 'ghi_chu': notes}

    def test_forecast_does_not_become_an_extra_observation_source(self):
        prediction = self.article('F-A', 'Đài tin', 'Dự báo mưa lớn tại Lạc Sơn',
                                  'Dự báo mưa lớn tại Lạc Sơn, có nguy cơ ngập đường.',
                                  '2026-06-01 06:00')
        observations = [
            self.article('O-A', 'Tin A', 'Mưa lớn tại Lạc Sơn làm ngập đường',
                         'Mưa lớn tại Lạc Sơn làm ngập đường, xe không thể đi qua.',
                         '2026-06-01 08:00', 'Phóng viên ghi nhận tại chỗ.'),
            self.article('O-B', 'Tin B', 'Đường ở Lạc Sơn ngập sau mưa lớn',
                         'Mưa lớn tại Lạc Sơn, phóng viên thấy xe đứng chờ trên đường ngập.',
                         '2026-06-01 09:00', 'Ghi nhận riêng; dẫn thêm dự báo mưa cho ngày mai.'),
        ]
        for articles in ([prediction] + observations, observations + [prediction]):
            groups = tools.nhom_chu_de(articles)
            by_ids = {frozenset(b['ma_bai'] for b in group): group for group in groups}
            self.assertEqual(set(by_ids), {frozenset({'F-A'}), frozenset({'O-A', 'O-B'})})
            self.assertEqual(len(tools.kiem_dang_lai(by_ids[frozenset({'O-A', 'O-B'})])['nguon_doc_lap']), 2)
            self.assertEqual(agent._nhan(tools.kiem_dang_lai(by_ids[frozenset({'F-A'})])), agent.NHAN_THIEU)

    def test_forecast_in_excerpt_or_metadata_is_kept_with_other_forecasts(self):
        articles = [
            self.article('P-A', 'Tin A', 'Lạc Sơn có mưa lớn diện rộng',
                         'Dự báo mưa lớn tại Lạc Sơn trong ngày mai.', '2026-06-01 06:00'),
            self.article('P-B', 'Tin B', 'Mưa lớn diện rộng tại Lạc Sơn',
                         'Lạc Sơn có mưa lớn trên diện rộng trong đợt mới.', '2026-06-01 07:00',
                         'Dự báo từ bản tin khí tượng.'),
        ]
        self.assertEqual(len(tools.nhom_chu_de(articles)), 1)

    def test_observation_with_background_forecast_remains_an_observation(self):
        articles = [
            self.article('N-A', 'Tin A', 'Đường Lạc Sơn ngập sau mưa',
                         'Đường ở Lạc Sơn bị ngập sau trận mưa sáng nay.', '2026-06-01 08:00',
                         'Ghi nhận tại chỗ; dẫn dự báo cho tối mai.'),
            self.article('N-B', 'Tin B', 'Mưa khiến đường Lạc Sơn ngập',
                         'Phóng viên ghi nhận đường Lạc Sơn ngập sau mưa.', '2026-06-01 09:00'),
        ]
        self.assertEqual(len(tools.nhom_chu_de(articles)), 1)

    def test_unrelated_forecasts_still_need_topic_similarity(self):
        articles = [
            self.article('U-A', 'Tin A', 'Dự báo mưa lớn tại Lạc Sơn',
                         'Dự báo mưa lớn tại Lạc Sơn gây ngập đường.', '2026-06-01 06:00'),
            self.article('U-B', 'Tin B', 'Dự báo doanh thu quý mới',
                         'Dự báo doanh thu công ty An Bình tăng nhờ xuất khẩu.', '2026-06-01 07:00'),
        ]
        self.assertEqual(len(tools.nhom_chu_de(articles)), 2)


class RetryTests(unittest.TestCase):
    def test_recovered_503_keeps_both_api_attempts_in_trace(self):
        reply = {'text': '{"ok":true}', 'model': 'test-real', 'tokens_in': 11, 'tokens_out': 5}
        tracing.begin('retry-test')
        try:
            with patch.object(ai, 'MODEL_PROVIDER', 'gemini'), \
                    patch.object(ai, '_call_gemini', side_effect=[ai.GeminiHTTPError(503, 'busy'), reply]), \
                    patch.object(agent, 'call_model', ai.call_model), \
                    patch.object(agent.time, 'sleep') as sleep:
                result = agent._goi_model_co_thu_lai('system', 'user')
            summary, events = tracing.end()
        finally:
            tracing.end()
        self.assertEqual(result, reply)
        self.assertEqual(summary['model_calls'], 2)
        self.assertEqual(summary['tokens_in'], 11)
        self.assertEqual(sum(e['kind'] == 'model' and bool(e.get('error')) for e in events), 1)
        sleep.assert_called_once_with(5)

    def test_overload_stops_after_three_attempts(self):
        with patch.object(agent, 'call_model', side_effect=ai.GeminiHTTPError(503, 'busy')) as model, \
                patch.object(agent.time, 'sleep') as sleep:
            with self.assertRaises(ai.GeminiHTTPError):
                agent._goi_model_co_thu_lai('system', 'user')
        self.assertEqual(model.call_count, 3)
        self.assertEqual([call.args[0] for call in sleep.call_args_list], [5, 10])

    def test_invalid_key_is_not_retried(self):
        with patch.object(agent, 'call_model', side_effect=ai.GeminiHTTPError(403, 'denied')) as model, \
                patch.object(agent.time, 'sleep') as sleep:
            with self.assertRaises(ai.GeminiHTTPError):
                agent._goi_model_co_thu_lai('system', 'user')
        model.assert_called_once()
        sleep.assert_not_called()

    def test_non_http_errors_are_not_retried(self):
        with patch.object(agent, 'call_model', side_effect=RuntimeError('missing usage')) as model, \
                patch.object(agent.time, 'sleep') as sleep:
            with self.assertRaisesRegex(RuntimeError, 'missing usage'):
                agent._goi_model_co_thu_lai('system', 'user')
        model.assert_called_once()
        sleep.assert_not_called()


class UsageTests(unittest.TestCase):
    def payload(self):
        return {'candidates': [{'content': {'parts': [{'text': 'suy luận riêng', 'thought': True}, {'text': '{"ok":true}'}]}}],
                'usageMetadata': {'promptTokenCount': 11, 'candidatesTokenCount': 5, 'thoughtsTokenCount': 7}}

    def test_usage_includes_thoughts_and_key_not_in_url(self):
        with patch.object(ai, 'API_KEY', 'test-key-never-used'), patch.object(ai, 'MODEL_NAME', 'test-model'), patch.object(ai, '_post_json', return_value=self.payload()) as post:
            result = ai._call_gemini('system', 'user')
        self.assertEqual(result['tokens_in'], 11)
        self.assertEqual(result['tokens_out'], 12)
        self.assertEqual(result['text'], '{"ok":true}')
        self.assertNotIn('test-key-never-used', post.call_args.args[0])
        self.assertEqual(post.call_args.args[2]['x-goog-api-key'], 'test-key-never-used')

    def test_missing_usage_is_an_error_not_a_token_estimate(self):
        payload = self.payload()
        payload.pop('usageMetadata')
        with patch.object(ai, 'API_KEY', 'test-key-never-used'), patch.object(ai, 'MODEL_NAME', 'test-model'), patch.object(ai, '_post_json', return_value=payload):
            with self.assertRaisesRegex(RuntimeError, 'usage'):
                ai._call_gemini('system', 'user')


if __name__ == '__main__':
    unittest.main()
