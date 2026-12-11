#!/usr/bin/env python3
"""Kiểm hai lỗi dễ mắc nhất của lazy-biz-law.

freshness: đọc references/freshness.json, báo chủ đề đã quá hạn rà hoặc chưa kiểm bản gốc.
answer:    kiểm một câu trả lời Markdown có câu xác thực, ngày rà, khối miễn trừ,
           và không nhắc "dự thảo" mà quên nói "chưa có hiệu lực".

Chỉ dùng thư viện chuẩn, không gửi dữ liệu ra ngoài.
"""
import argparse
import datetime as dt
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FRESHNESS = ROOT / "references" / "freshness.json"
WEAK_STATUSES = {"VALIDITY_UNCONFIRMED", "SECONDARY_ONLY", "DRAFT_ONLY", "NOT_FOUND"}


def norm(text):
    """Chuẩn hóa NFC và chữ thường để so khớp tiếng Việt ổn định."""
    return unicodedata.normalize("NFC", text).lower()


def parse_date(value):
    return dt.date.fromisoformat(value)


def check_freshness(data, today, max_days, topic=None):
    """Trả danh sách (mã, mức, thông điệp). Mức: ok, warn, stale."""
    rows = []
    topics = data["topics"]
    if topic:
        topics = [t for t in topics if t["id"] == topic]
        if not topics:
            raise KeyError(topic)
    for item in topics:
        reviewed = parse_date(item["reviewed"])
        age = (today - reviewed).days
        status = item["status"]
        if age > max_days:
            level = "stale"
            msg = f"rà ngày {reviewed:%d/%m/%Y}, đã {age} ngày (quá {max_days}); phải kiểm lại trước khi dùng"
        elif status in WEAK_STATUSES:
            level = "warn"
            msg = f"rà ngày {reviewed:%d/%m/%Y}, nhãn {status}; nói rõ giới hạn trong câu trả lời"
        else:
            level = "ok"
            msg = f"rà ngày {reviewed:%d/%m/%Y}, nhãn {status}"
        rows.append((item["id"], level, msg))
    return rows


VERIFY_PATTERNS = ("xác thực lại", "kiểm tra lại văn bản gốc", "kiểm lại văn bản gốc")
DATE_RE = re.compile(r"\b\d{2}/\d{2}/\d{4}\b")


def check_answer(text):
    """Trả danh sách lỗi; rỗng nghĩa là đạt."""
    t = norm(text)
    errors = []
    if not any(p in t for p in VERIFY_PATTERNS):
        errors.append("thiếu câu nhắc xác thực lại thông tin mới nhất")
    if not DATE_RE.search(text):
        errors.append("thiếu ngày rà dạng dd/mm/yyyy")
    has_block = "miễn trừ trách nhiệm" in t
    has_short = "không phải tư vấn pháp lý" in t
    if not (has_block or has_short):
        errors.append("thiếu khối miễn trừ trách nhiệm hoặc dòng rút gọn")
    if "dự thảo" in t and "chưa có hiệu lực" not in t:
        errors.append("nhắc dự thảo nhưng không nói 'chưa có hiệu lực'")
    if "[dd/mm/yyyy]" in t:
        errors.append("còn placeholder [dd/mm/yyyy] chưa thay bằng ngày rà thật")
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("freshness", help="báo chủ đề quá hạn rà")
    f.add_argument("--topic", help="mã chủ đề trong freshness.json")
    f.add_argument("--today", help="YYYY-MM-DD, mặc định hôm nay")
    f.add_argument("--max-days", type=int, default=None)
    f.add_argument("--file", type=Path, default=FRESHNESS)
    a = sub.add_parser("answer", help="kiểm một câu trả lời Markdown")
    a.add_argument("path", type=Path, help="file Markdown, hoặc - để đọc stdin")
    args = parser.parse_args(argv)

    if args.cmd == "freshness":
        data = json.loads(args.file.read_text(encoding="utf-8"))
        today = parse_date(args.today) if args.today else dt.date.today()
        max_days = args.max_days or data.get("max_age_days", 30)
        try:
            rows = check_freshness(data, today, max_days, args.topic)
        except KeyError:
            ids = ", ".join(t["id"] for t in data["topics"])
            print(f"Không có chủ đề '{args.topic}'. Mã hợp lệ: {ids}", file=sys.stderr)
            return 2
        for tid, level, msg in rows:
            print(f"[{level.upper():5}] {tid}: {msg}")
        return 1 if any(level == "stale" for _, level, _ in rows) else 0

    text = sys.stdin.read() if str(args.path) == "-" else args.path.read_text(encoding="utf-8")
    errors = check_answer(text)
    for e in errors:
        print(f"LỖI: {e}")
    if not errors:
        print("ĐẠT: có câu xác thực, ngày rà và khối miễn trừ")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
