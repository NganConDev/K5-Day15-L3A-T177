"""Kiểm offline các ràng buộc quanh quyết định AI; không gọi API hoặc dùng benchmark làm code."""
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'codebase'))
import agent
import ai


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
