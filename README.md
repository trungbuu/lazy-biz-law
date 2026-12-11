# Lazy Biz Law

**Skill tra cứu pháp lý, thuế, kế toán và lao động cho hộ kinh doanh và công ty một người tại Việt Nam.** Phiên bản 2.0.0, mốc rà 11/12/2026.

> **Cần xác thực lại thông tin mới nhất trước khi sử dụng.** Đây là thông tin tham khảo, không phải tư vấn pháp lý, thuế hay kế toán. Đọc [DISCLAIMER.md](DISCLAIMER.md) trước khi dùng.

Phát triển từ [opc-vn-business-law](https://github.com/diginno-net/opc-vn-business-law) của Diginno (CC BY 4.0). Danh sách thay đổi ở [NOTICE.md](NOTICE.md).

## Khác gì bản gốc

| Điểm | Bản gốc 1.6.0 | Lazy Biz Law 2.0.0 |
|---|---|---|
| Miễn trừ trách nhiệm | Có dòng ngắn cuối câu trả lời tư vấn | Mọi câu trả lời, kể cả câu tra cứu một dòng, có câu nhắc xác thực kèm ngày rà và khối miễn trừ |
| Hạn dùng dữ liệu | Ghi trong văn bản | `references/freshness.json` theo từng chủ đề, script báo chủ đề quá 30 ngày |
| Cập nhật | Rà đến 30/10 (thuế), 07/12 (hàng qua sàn) | Thêm đợt rà 11/12/2026: `references/14-cap-nhat-2026-12.md` |
| Lịch tuân thủ | Rải trong nhiều file | Một bảng lịch 12/2026 đến 03/2027 và quy trình H |
| Kiểm câu trả lời | Không có | `scripts/lazy_check.py answer` báo thiếu miễn trừ, thiếu câu xác thực |
| `SKILL.md` | 244 dòng | Dưới 170 dòng, chi tiết đẩy sang `references/` |

## Cài đặt nhanh

Cách 1, clone từ GitHub (Claude Code):

```bash
git clone https://github.com/trungbuu/lazy-biz-law.git ~/.claude/skills/lazy-biz-law
```

Cách 2, tải `lazy-biz-law-2.0.0.zip` ở mục [Releases](https://github.com/trungbuu/lazy-biz-law/releases), giải nén gói `lazy-biz-law-2.0.0.zip`, được thư mục `lazy-biz-law/`. Chép thư mục đó vào nơi agent đọc skill, giữ `SKILL.md` ở gốc.

| Agent | Thư mục đích |
|---|---|
| Claude Code | `~/.claude/skills/lazy-biz-law/` |
| Codex | `~/.codex/skills/lazy-biz-law/` |
| OpenCode | `~/.config/opencode/skills/lazy-biz-law/` |
| Claude.ai, Claude Desktop | Settings → Capabilities → Skills → Upload, chọn file zip |

Trên macOS hoặc Linux với Claude Code:

```bash
mkdir -p ~/.claude/skills && unzip -o ~/Downloads/lazy-biz-law-2.0.0.zip -d ~/.claude/skills/
```

Kiểm sau khi cài (cần Python 3.10 trở lên, không cần thư viện ngoài):

```bash
cd ~/.claude/skills/lazy-biz-law && python3 -m unittest discover -s tests -q
```

Xem chủ đề nào đã quá 30 ngày chưa rà lại (dòng `STALE` là chủ đề phải kiểm văn bản gốc trước khi dùng; lệnh trả mã 1 khi có dòng này):

```bash
python3 ~/.claude/skills/lazy-biz-law/scripts/lazy_check.py freshness
```

Gỡ cài đặt: xóa thư mục `~/.claude/skills/lazy-biz-law/`.

## Cách dùng

Hỏi bằng tiếng Việt tự nhiên, agent tự nạp skill khi câu hỏi khớp:

- “Tôi là hộ kinh doanh bán online, doanh thu năm nay khoảng 2 tỷ. Năm 2027 phải lưu ý gì về thuế và hóa đơn?”
- “Công ty TNHH một thành viên 8 nhân viên văn phòng ở TP.HCM, cuối năm phải nộp những báo cáo lao động nào, hạn bao giờ?”
- “Có nên chuyển hộ kinh doanh lên công ty không? Tôi có 2 cửa hàng và muốn vay vốn.”
- “Bài này nói miễn thuế hàng dưới 1 triệu qua sàn, đúng không, ảnh hưởng gì tới shop tôi?”
- “Lập lịch tuân thủ từ nay đến hết quý 1/2027 cho công ty siêu nhỏ 3 lao động.”

Câu trả lời có cấu trúc: kết luận ngắn, căn cứ có nhãn kiểm chứng, phân tích theo trường hợp, rủi ro, việc cần làm, và khối miễn trừ có ngày rà.

Lỗi hay gặp: hỏi thiếu loại chủ thể (hộ hay công ty) và tỉnh, nên agent hỏi lại tối đa 5 câu; hỏi về dự thảo như luật đang áp dụng; mong script tính ra số thuế thực nộp. Script chỉ đánh giá điều kiện và mô phỏng trước ưu đãi.

## Nội dung gói

| Thư mục, file | Nội dung |
|---|---|
| `SKILL.md` | Luật cứng, bản đồ tài liệu, nguyên tắc, mẫu câu trả lời |
| `DISCLAIMER.md` | Tuyên bố miễn trừ đầy đủ, có bản tiếng Anh tóm tắt |
| `references/00`–`13` | Chuyên đề của bản gốc: mô hình, quản trị, kế toán, thuế, HKD và hóa đơn, lao động, hàng qua sàn, kiểm tin |
| `references/14-cap-nhat-2026-12.md` | Đợt cập nhật 11/12/2026 |
| `references/15-quy-trinh-A-G.md` | Quy trình chi tiết |
| `references/freshness.json` | Ngày rà và nhãn từng chủ đề |
| `assets/` | Checklist 85 nghĩa vụ, thủ tục đăng ký, chuyển đổi, điều lệ mẫu, danh bạ Sở Nội vụ, lịch tuân thủ |
| `scripts/` | `so_sanh_thue.py` (cổng và mô phỏng TNDN), `lazy_check.py`, `run_evals.py` |
| `tests/`, `evals/` | Kiểm thử script và bộ kịch bản đánh giá |

## Phạm vi

**Có:** chọn mô hình, chuyển hộ lên công ty, quản trị công ty một người, kế toán siêu nhỏ, thuế cơ bản, HKD và hóa đơn, báo cáo lao động, hàng nhập qua sàn, kiểm tin chính sách, lịch tuân thủ.

**Không:** tranh chấp, tố tụng, M&A, đầu tư nước ngoài, phá sản, đất đai, ngành có điều kiện phức tạp, tự kê khai hay phát hành, sửa hóa đơn thật.

## Giấy phép

Nội dung CC BY 4.0, script MIT. Khi chia sẻ lại, ghi công cả hai lớp:

> Dựa trên `lazy-biz-law`, phát triển từ `opc-vn-business-law` của Diginno (CC BY 4.0).
