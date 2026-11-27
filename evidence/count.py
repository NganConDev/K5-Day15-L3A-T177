"""Đếm số bài chỉ dẫn lại một nguồn gốc chung trong data/bai_bao.csv (evidence/data-mining.md).
Chạy: python evidence/count.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "codebase"))
from tools import doc_tap_bai, nhom_chu_de, kiem_dang_lai

tong = dan_lai = 0
for tap in ("T1", "T2", "T3"):
    t = doc_tap_bai(tap)
    for g in nhom_chu_de(t["bai"]):
        k = kiem_dang_lai(g)
        tong += len(g)
        dan_lai += len(k["dang_lai"])
        print("%s · %d bài · %d nguồn gốc độc lập · %d bài dẫn lại · %s"
              % (tap, len(g), len(k["nguon_doc_lap"]), len(k["dang_lai"]), g[0]["tieu_de"][:60]))
print("Tổng: %d/%d bài chỉ dẫn lại một nguồn gốc chung (%.0f%%)" % (dan_lai, tong, 100.0 * dan_lai / tong))
