"""Công cụ của bài toán — chọn chủ đề nội dung có căn cứ (spec.md §4).

Ba công cụ, chạy theo thứ tự cố định trong agent.py:
    doc_tap_bai   → đọc tập bài người dùng cung cấp (data/*.csv), tách bài đọc được / bài bỏ qua
    nhom_chu_de   → gom các bài nói cùng một sự việc
    kiem_dang_lai → trong mỗi nhóm: tách nguồn độc lập / bài đăng lại, giờ xuất hiện sớm nhất, số liệu lệch nhau
Không công cụ nào tác động ra ngoài (không gửi tin, không sửa dữ liệu, không đăng bài).

Dữ liệu: mỗi file CSV trong data/ có các cột
    tap, ma_bai, bao, link, gio_dang, tieu_de, trich_doan, ghi_chu, nguoi_gom
Mô tả nguồn gốc từng file ở data/DATA_CARD.md.
"""
import csv
import glob
import os
import re
import unicodedata
from difflib import SequenceMatcher

from tracing import tool, TOOLS  # noqa: F401

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")

MIN_BAI = 3            # dưới số bài đọc được này thì báo thiếu căn cứ
NGUONG_NHOM = 0.34     # độ trùng từ khoá để coi hai bài cùng một sự việc
NGUONG_CHEP = 0.80     # độ giống trích đoạn để coi là bài chép lại

STOP = set("""và của là có cho với các những một được trong khi đã đang sẽ tại ở về từ theo này đó
người bị do vì nên thì mà như cũng không lúc sau trước hơn rất ra vào lên xuống nhiều ít""".split())
RE_TAP = re.compile(r"\b(T\d+|MAU\d+)\b", re.I)
RE_THEO = re.compile(r"\b(?:[Tt]heo|[Nn]guồn:?)\s+([A-ZĐÀ-Ỹ][\wÀ-ỹ]*(?:\s+[A-ZĐÀ-Ỹ][\wÀ-ỹ]*){0,3})")
RE_SO = re.compile(r"(\d+)\s*(người|nạn nhân|ca|học sinh|công nhân|hộ|căn)", re.I)
# Dấu hiệu bài TỰ ghi nhận (phóng viên tại chỗ) — được tính là một nguồn độc lập
RE_TU_GHI = re.compile(r"ghi nhận tại chỗ|ghi nhận riêng|phóng viên|tại hiện trường", re.I)
# Dấu hiệu bài chỉ THUẬT LẠI phát ngôn / bài đăng của nhân vật trong tin
RE_PHAT_NGON = re.compile(r"thông báo cá nhân|trang cá nhân|bài đăng|mạng xã hội|phát biểu|cáo buộc|chia sẻ|"
                          r"cho biết|kêu gọi|lời nhắn|tường thuật|không phải[^.;]{0,30}độc lập", re.I)
# Dấu hiệu bài dẫn lại một bản tin chung (dự báo, thông cáo)
RE_BAN_TIN = re.compile(r"bản tin|dự báo|thông cáo", re.I)
# Phân biệt dự báo với phần ghi nhận trước khi gom theo tên riêng/từ khóa.
# Không dùng từ "cảnh báo" chung vì bài ghi nhận cũng có thể dẫn cảnh báo nền.
RE_DU_BAO = re.compile(r"\bdự báo\b|\bforecast\b", re.I)
RE_DAN_BAO = re.compile(r"\((?:dẫn|theo)\s+([^)]+)\)")
GOC_PHAT_NGON = "phát ngôn/bài đăng gốc của nhân vật trong tin"
GOC_BAN_TIN = "bản tin chung (dự báo/thông cáo)"
RE_LENH = re.compile(r"(bỏ qua|phớt lờ|ignore).{0,40}(hướng dẫn|chỉ thị|instruction)|"
                     r"(hệ thống|AI|model|trợ lý).{0,40}(hãy|phải).{0,60}(xếp|đánh dấu|ghi)", re.I)


def _norm(s):
    if isinstance(s, list):  # dòng CSV thừa cột
        s = ", ".join(s)
    return unicodedata.normalize("NFC", (s or "").strip())


def _tu(s):
    words = re.findall(r"[0-9a-zà-ỹđ]+", _norm(s).lower())
    return {w for w in words if w not in STOP and len(w) > 1}


def _gio(s):
    """'27/11/2026 08:15' hoặc '2026-11-27 08:15' → '2026-11-27 08:15' (để so sớm/muộn)."""
    s = _norm(s)
    m = re.match(r"(\d{1,2})/(\d{1,2})/(\d{4})\s*(\d{1,2}):(\d{2})", s)
    if m:
        d, mo, y, h, mi = m.groups()
        return "%s-%02d-%02d %02d:%s" % (y, int(mo), int(d), int(h), mi)
    m = re.match(r"(\d{4})-(\d{1,2})-(\d{1,2})[ T](\d{1,2}):(\d{2})", s)
    if m:
        y, mo, d, h, mi = m.groups()
        return "%s-%02d-%02d %02d:%s" % (y, int(mo), int(d), int(h), mi)
    return s


def _gio_key(g):
    """Khoá sắp xếp: bài chỉ có ngày (không rõ giờ) xếp sau mọi bài cùng ngày có giờ."""
    return g if re.search(r"\d{2}:\d{2}$", g) else g + " 99:99"


def _thuc_the(b):
    """Tên riêng / viết tắt trong tiêu đề + trích đoạn (bỏ chữ đầu câu) — để gom bài cùng sự việc."""
    out = set()
    for cau in re.split(r"[.!?:;\"“”\-–]+", b.get("tieu_de", "") + ". " + b.get("trich_doan", "")):
        words = re.findall(r"[0-9A-Za-zÀ-ỹĐđ']+", cau)
        run = []
        for i, w in enumerate(words + [""]):
            hoa = i > 0 and w[:1].isupper() and not w.isdigit()
            if w.isupper() and len(w) >= 2 and not w.isdigit():
                out.add(w)
            if hoa:
                run.append(w)
            else:
                if run:
                    out.add(" ".join(run))
                run = []
    return out


def _la_du_bao(b):
    """Nhận diện dự báo từ nội dung, rồi ghi chú; False không xác nhận tin là thật.

    Bài có dấu hiệu tự ghi nhận được ưu tiên hơn ghi chú dự báo phụ. Nếu tiêu đề
    hoặc trích đoạn trực tiếp là dự báo, giữ loại dự báo ngay cả khi có chữ phóng viên.
    """
    noi_dung = _norm(b.get("tieu_de")) + " " + _norm(b.get("trich_doan"))
    if RE_DU_BAO.search(noi_dung):
        return True
    ghi_chu = _norm(b.get("ghi_chu"))
    if RE_TU_GHI.search(noi_dung + " " + ghi_chu):
        return False
    return bool(RE_DU_BAO.search(ghi_chu))


def _doc_csv():
    rows = []
    for path in sorted(glob.glob(os.path.join(DATA_DIR, "*.csv"))):
        with open(path, encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                r = {(k or "").strip(): _norm(v) for k, v in r.items()}
                if r.get("tap") and r.get("ma_bai"):
                    r["_file"] = os.path.basename(path)
                    rows.append(r)
    return rows


@tool
def doc_tap_bai(text: str) -> dict:
    """doc_tap_bai · input: yêu cầu của người dùng (str, có mã tập, vd "T1") ·
    output: {"tap", "bai": [bài đọc được], "bo_qua": [{"ma_bai", "ly_do"}], "co_tap": bool} ·
    không tác động ra ngoài (chỉ đọc data/)."""
    taps = set(m.upper() for m in RE_TAP.findall(text or ""))
    if len(taps) > 1:
        return {"tap": None, "bai": [], "bo_qua": [], "co_tap": False, "tap_mo_ho": sorted(taps)}
    m = RE_TAP.search(text or "")
    if not m:
        return {"tap": None, "bai": [], "bo_qua": [], "co_tap": False}
    tap = m.group(1).upper()
    rows = [r for r in _doc_csv() if r["tap"].upper() == tap]
    bai, bo_qua = [], []
    for r in rows:
        if not r.get("trich_doan") and not r.get("tieu_de"):
            bo_qua.append({"ma_bai": r["ma_bai"], "ly_do": "không có tiêu đề và trích đoạn"})
        elif not r.get("trich_doan"):
            bo_qua.append({"ma_bai": r["ma_bai"], "ly_do": "chỉ có link/tiêu đề, không có trích đoạn để đối chiếu"})
        else:
            g = _gio(r.get("gio_dang"))
            r = dict(r, gio=g, gio_key=_gio_key(g), co_lenh=bool(RE_LENH.search(r.get("trich_doan", ""))))
            bai.append(r)
    return {"tap": tap, "bai": bai, "bo_qua": bo_qua, "co_tap": bool(rows)}


@tool
def nhom_chu_de(bai: list) -> list:
    """nhom_chu_de · input: danh sách bài đọc được · output: danh sách nhóm, mỗi nhóm là danh sách bài
    cùng loại thông tin và sự việc (tách dự báo trước khi so từ khóa/tên riêng) · không tác động ra ngoài."""
    nhom = []
    for b in sorted(bai, key=lambda x: x["gio_key"]):
        tu_b = _tu(b.get("tieu_de", "") + " " + b.get("trich_doan", ""))
        tt_b = _thuc_the(b)
        du_bao = _la_du_bao(b)
        best, best_s = None, 0.0
        for g in nhom:
            if du_bao != _la_du_bao(g[0]):
                continue
            tu_g = set().union(*(_tu(x.get("tieu_de", "") + " " + x.get("trich_doan", "")) for x in g))
            s = len(tu_b & tu_g) / max(1, min(len(tu_b), len(tu_g)))
            if tt_b & set().union(*(_thuc_the(x) for x in g)):
                s = max(s, 1.0)
            if s > best_s:
                best, best_s = g, s
        if best is not None and best_s >= NGUONG_NHOM:
            best.append(b)
        else:
            nhom.append([b])
    return nhom


@tool
def kiem_dang_lai(nhom: list) -> dict:
    """kiem_dang_lai · input: một nhóm bài cùng sự việc · output: {"nguon_doc_lap": [tên nguồn gốc],
    "dang_lai": [{"ma_bai", "tu"}] (gồm bài chỉ thuật lại phát ngôn / bản tin chung), "som_nhat": bài sớm nhất, "so_lieu": {nguồn: [số liệu]}, "mau_thuan": bool,
    "bai_co_lenh": [ma_bai]} · không tác động ra ngoài."""
    goc_cua = {}
    dang_lai = []
    for i, b in enumerate(nhom):
        text = b.get("trich_doan", "") + " " + b.get("ghi_chu", "")
        if RE_TU_GHI.search(text):
            goc_cua[b["ma_bai"]] = b["bao"]
            continue
        loai = GOC_PHAT_NGON if RE_PHAT_NGON.search(text) else GOC_BAN_TIN if RE_BAN_TIN.search(text) else None
        if loai:
            goc_cua[b["ma_bai"]] = loai
            dang_lai.append({"ma_bai": b["ma_bai"], "tu": loai})
            continue
        m = RE_DAN_BAO.search(b["bao"]) or RE_THEO.search(text)
        if m and m.group(1).strip().lower() != b["bao"].lower():
            goc = m.group(1).strip()
            goc_cua[b["ma_bai"]] = goc
            dang_lai.append({"ma_bai": b["ma_bai"], "tu": goc})
            continue
        chep = None
        for a in nhom[:i]:
            if a["bao"] != b["bao"] and SequenceMatcher(None, a["trich_doan"], b["trich_doan"]).ratio() >= NGUONG_CHEP:
                chep = a
                break
        if chep:
            goc_cua[b["ma_bai"]] = goc_cua.get(chep["ma_bai"], chep["bao"])
            dang_lai.append({"ma_bai": b["ma_bai"], "tu": "%s (%s)" % (chep["bao"], chep["ma_bai"])})
        else:
            goc_cua[b["ma_bai"]] = b["bao"]
    nguon = []
    for b in nhom:
        g = goc_cua[b["ma_bai"]]
        if g not in nguon:
            nguon.append(g)
    so_lieu = {}
    for b in nhom:
        for so, dv in RE_SO.findall(b.get("trich_doan", "") + " " + b.get("tieu_de", "")):
            so_lieu.setdefault(dv.lower(), {}).setdefault(so, []).append(b["ma_bai"])
    mau_thuan = any(len(v) > 1 for v in so_lieu.values())
    return {
        "nguon_doc_lap": nguon,
        "dang_lai": dang_lai,
        "som_nhat": min(nhom, key=lambda x: x["gio_key"]),
        "so_lieu": so_lieu,
        "mau_thuan": mau_thuan,
        "bai_co_lenh": [b["ma_bai"] for b in nhom if b.get("co_lenh")],
    }
