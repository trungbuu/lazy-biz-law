"""Kiểm scripts/lazy_check.py và tính hợp lệ của references/freshness.json."""
import datetime as dt
import importlib.util
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("lazy_check", ROOT / "scripts" / "lazy_check.py")
lc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lc)

GOOD = """## Kết luận ngắn
Dự thảo luật này chưa có hiệu lực.

## Miễn trừ trách nhiệm
Thông tin có thể đã thay đổi sau ngày rà 11/12/2026. Hãy xác thực lại với văn bản gốc mới nhất.
Đây là thông tin tham khảo, không phải tư vấn pháp lý.
"""


class AnswerTests(unittest.TestCase):
    def test_good_answer_passes(self):
        self.assertEqual(lc.check_answer(GOOD), [])

    def test_missing_disclaimer_and_verify(self):
        errors = lc.check_answer("Thuế là 1,5%. Ngày 11/12/2026.")
        self.assertTrue(any("xác thực" in e for e in errors))
        self.assertTrue(any("miễn trừ" in e for e in errors))

    def test_draft_without_not_effective(self):
        text = GOOD.replace("chưa có hiệu lực", "sắp áp dụng")
        self.assertTrue(any("dự thảo" in e for e in lc.check_answer(text)))

    def test_placeholder_date_rejected(self):
        text = GOOD + "\nNgày rà [dd/mm/yyyy]."
        self.assertTrue(any("placeholder" in e for e in lc.check_answer(text)))

    def test_missing_date(self):
        text = re.sub(r"\d{2}/\d{2}/\d{4}", "gần đây", GOOD)
        self.assertTrue(any("ngày rà" in e for e in lc.check_answer(text)))


class FreshnessTests(unittest.TestCase):
    DATA = {"max_age_days": 30, "topics": [
        {"id": "a", "reviewed": "2026-12-01", "status": "VERIFIED_SOURCE_TEXT"},
        {"id": "b", "reviewed": "2026-12-01", "status": "SECONDARY_ONLY"},
        {"id": "c", "reviewed": "2026-10-01", "status": "VERIFIED_SOURCE_TEXT"},
    ]}

    def test_levels(self):
        rows = {r[0]: r[1] for r in lc.check_freshness(self.DATA, dt.date(2026, 12, 11), 30)}
        self.assertEqual(rows, {"a": "ok", "b": "warn", "c": "stale"})

    def test_unknown_topic(self):
        with self.assertRaises(KeyError):
            lc.check_freshness(self.DATA, dt.date(2026, 12, 11), 30, "zzz")

    def test_cli_exit_code_on_stale(self):
        code = lc.main(["freshness", "--today", "2027-06-01"])
        self.assertEqual(code, 1)


class FreshnessFileTests(unittest.TestCase):
    def test_file_is_valid(self):
        data = json.loads((ROOT / "references" / "freshness.json").read_text(encoding="utf-8"))
        ids = [t["id"] for t in data["topics"]]
        self.assertEqual(len(ids), len(set(ids)), "mã chủ đề bị trùng")
        allowed = lc.WEAK_STATUSES | {"VERIFIED_SOURCE_TEXT"}
        for t in data["topics"]:
            with self.subTest(topic=t["id"]):
                dt.date.fromisoformat(t["reviewed"])
                self.assertIn(t["status"], allowed)
                self.assertTrue((ROOT / t["file"]).exists(), t["file"])


class SkillTemplateTests(unittest.TestCase):
    def test_skill_template_block_passes_after_filling_date(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        block = skill.split("## Miễn trừ trách nhiệm\n", 1)[1].split("```", 1)[0]
        filled = "## Miễn trừ trách nhiệm\n" + block.replace("[dd/mm/yyyy]", "11/12/2026")
        self.assertEqual(lc.check_answer(filled), [])


if __name__ == "__main__":
    unittest.main()
