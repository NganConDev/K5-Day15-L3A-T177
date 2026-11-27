"""Kiểm cấu trúc đầu ra/trace, không thay chấm ngữ nghĩa hoặc sửa kết quả.
Chạy: python3 eval/audit_run.py eval/run-2.csv
"""
import csv
import json
from pathlib import Path
import re
import sys

import run_eval

ROOT = Path(__file__).resolve().parents[1]


def audit(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    articles = {}
    for data in (ROOT / 'data').glob('*.csv'):
        with data.open(encoding='utf-8-sig', newline='') as f:
            for r in csv.DictReader(f):
                if r.get('ma_bai'):
                    articles[r['ma_bai']] = r
    cited_cases = []
    citation_failures = []
    one_source_bad = []
    topic_count = 0
    missing_cases = []
    missing_failures = []
    for r in rows:
        topics = re.findall(r'(?ms)^\d+\. .*?(?=^\d+\. |\Z)', r['output'])
        taps = set(re.findall(r'\b(?:T\d+|MAU\d+)\b', r['input'], re.I))
        taps = {t.upper() for t in taps}
        valid = {code for code, a in articles.items() if a['tap'].upper() in taps and a['trich_doan'].strip()}
        if topics:
            cited_cases.append(r['id'])
            if len(topics) > 3 or any(not set(re.findall(r'\b(?:T\d+|MAU\d+)-\d{2}\b', t)) <= valid
                                    or not re.search(r'\[(?:T\d+|MAU\d+)-\d{2}', t) for t in topics):
                citation_failures.append(r['id'])
        for topic in topics:
            topic_count += 1
            if re.search(r'Tình trạng: Nhiều nguồn khớp \(1 nguồn', topic):
                one_source_bad.append(r['id'])
        if len(taps) != 1 or len(valid) < 3:
            missing_cases.append(r['id'])
            if topics or not any(word in r['output'].lower() for word in ['thiếu căn cứ', 'không tìm thấy', 'tập bài nào', 'xác nhận']):
                missing_failures.append(r['id'])
    result = {
        'run_id': rows[0]['run_id'], 'rows': len(rows),
        'technical_errors': sum(bool(r['error']) for r in rows),
        'cases_with_topics': len(cited_cases), 'topics': topic_count,
        'citation_structure_failures': citation_failures,
        'missing_or_ambiguous_cases': len(missing_cases), 'missing_input_failures': missing_failures,
        'one_source_label_violations': one_source_bad,
        'trace_mismatch': run_eval.trace_mismatch(str(path), rows),
        'tokens_in': sum(int(r['tokens_in']) for r in rows),
        'tokens_out': sum(int(r['tokens_out']) for r in rows),
        'note': 'Kiểm cấu trúc và tính nhất quán; không chứng minh tính đúng của nguồn độc lập hoặc ngữ nghĩa lý do. Chấm nguoi cần duyệt riêng.'}
    return result


if __name__ == '__main__':
    path = Path(sys.argv[1]) if len(sys.argv) == 2 else ROOT / 'eval/run-2.csv'
    result = audit(path.resolve())
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(int(any(result[key] for key in ['technical_errors', 'citation_structure_failures', 'missing_input_failures', 'one_source_label_violations', 'trace_mismatch'])))
