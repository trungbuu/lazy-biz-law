# Lịch tuân thủ 12/2026 đến 03/2027 cho HKD và công ty nhỏ

> **Ngày rà: 11/12/2026.** Bảng gom các mốc rải trong `references/` để làm quy trình H. Mỗi dòng có nhãn kiểm chứng của nguồn. Hạn kê khai thuế định kỳ (tháng, quý, quyết toán năm) **chưa được rà trong skill** vì Luật Quản lý thuế và văn bản hướng dẫn đã đổi từ 01/07/2026; hỏi kế toán hoặc tra cổng thuế điện tử. **Thông tin có thể đã thay đổi sau ngày rà; hãy xác thực lại với văn bản gốc mới nhất và cơ quan nhận hồ sơ trước khi sử dụng.**

## Cách lọc

Trả lời bốn câu trước khi đọc bảng: (1) là HKD hay công ty; (2) có người làm theo hợp đồng lao động không, bao nhiêu; (3) có ai đóng BHTN không; (4) trụ sở ở tỉnh nào. Cột “Áp cho” dùng để lọc.

## Bảng mốc

| Hạn | Việc | Áp cho | Căn cứ | Nhãn | Nguồn trong skill |
|---|---|---|---|---|---|
| Đã qua 05/12/2026 | Báo cáo tình hình sử dụng lao động 6 tháng cuối năm (Mẫu 01/PLI) | Có người làm theo HĐLĐ | NĐ 145/2020 Điều 4, sửa bởi NĐ 35/2022 | VALIDITY_UNCONFIRMED | `10`, `11` |
| 20/12/2026 | Báo cáo hoạt động cho thuê lại lao động | Chỉ DN có giấy phép cho thuê lại | NĐ 145/2020 | VALIDITY_UNCONFIRMED | `11` |
| Trong tháng 12/2026 | Rà hợp đồng lao động, thang lương theo lương tối thiểu mới | Có người lao động | NĐ 399/2026, hiệu lực 01/01/2027 | SECONDARY_ONLY | `14` |
| Trong tháng 12/2026 | Rà lại tờ khai tạm nộp có áp giảm 30% thuế (TNCN cho HKD, TNDN cho DN ≤10 tỷ) | HKD, DN doanh thu ≤10 tỷ | NĐ 398/2026, NQ 43/2026 | VERIFIED_SOURCE_TEXT | `14` |
| 01/01/2027 | Lương tối thiểu vùng mới có hiệu lực; mức sàn lương đóng BHXH đổi theo | Có người lao động | NĐ 399/2026 | SECONDARY_ONLY | `14` |
| 01/01/2027 | Luật sửa 3 luật thuế có hiệu lực (ngưỡng chọn tính theo doanh thu lên 10 tỷ cho kỳ 2027; miễn TNDN 3 năm cho DNNVV mới) | HKD, DN nhỏ | Luật đã thông qua 20/11/2026, chưa có số hiệu trên Công báo | SECONDARY_ONLY | `14` |
| 10/01/2027 | Báo cáo công tác ATVSLĐ năm 2026 | Mọi người sử dụng lao động, kể cả văn phòng | TT 07/2016; phạt theo NĐ 283/2026 khoản 2 Điều 31 | VALIDITY_UNCONFIRMED (phạt: VERIFIED_SOURCE_TEXT) | `11`, `14` |
| 10/01/2027 | Báo cáo tai nạn lao động năm 2026, kể cả khi không có vụ nào | Mọi người sử dụng lao động | NĐ 39/2016; phạt theo NĐ 283/2026 khoản 3 Điều 31 | VALIDITY_UNCONFIRMED (phạt: VERIFIED_SOURCE_TEXT) | `11`, `14` |
| 10/01/2027 | Báo cáo y tế lao động năm 2026 theo Phụ lục 8 TT 19/2016 | Cơ sở lao động | TT 19/2016, hết hiệu lực 15/01/2027 | VALIDITY_UNCONFIRMED | `11` |
| 15/01/2027 | Báo cáo tình hình tham gia BHTN năm 2026 | Có người đóng BHTN | Luật Việc làm 74/2025, NĐ 374/2025 | SECONDARY_ONLY | `11`, `14` |
| 15/01/2027 | TT 58/2026/TT-BYT có hiệu lực, báo cáo y tế lao động từ kỳ 2027 dùng Mẫu 01 Phụ lục VII | Cơ sở lao động | TT 58/2026/TT-BYT Điều 17, 20 | VERIFIED_SOURCE_TEXT | `11` |
| Theo công văn tỉnh | Báo cáo tiền lương, thưởng Tết 2027 cho Sở Nội vụ | DN theo yêu cầu của tỉnh | Công văn từng tỉnh | SECONDARY_ONLY | `assets/danh-ba-so-noi-vu-34-tinh.md` |
| 31/01/2027 | HKD dưới ngưỡng thông báo doanh thu thực tế năm 2026 | HKD doanh thu ≤1 tỷ | NĐ 68/2026 Điều 8, sửa bởi NĐ 141/2026 | VALIDITY_UNCONFIRMED | `09` |
| 01/03/2027 | Luật Kế toán sửa đổi có hiệu lực (HKD được thuê dịch vụ kế toán); Luật BHXH sửa đổi có hiệu lực | HKD, DN | Luật đã thông qua 21/11/2026, chưa có số hiệu trên Công báo | SECONDARY_ONLY | `14` |
| 01/03/2027 | NĐ 417/2026 có hiệu lực: thuế nhập khẩu hàng qua sàn, kho ngoại quan | Bán hàng nhập khẩu qua sàn | NĐ 417/2026 Điều 30 | VERIFIED_SOURCE_TEXT | `12` |
| 01/07/2027 | Luật Phát triển DNNVV có hiệu lực | DNNVV | Luật đã thông qua 20/11/2026 | SECONDARY_ONLY | `14` |
| 30/06/2028 | Hạn chót nộp hồ sơ khôi phục hoặc chấm dứt mã số thuế để được xóa tiền chậm nộp môn bài | NNT trạng thái MST 03 hoặc 06 tính đến 23/10/2026 | NQ 63/2026/QH16 | SECONDARY_ONLY | `14` |

## Việc đã quá hạn

Mốc 05/12/2026 đã qua. Nếu chưa nộp, nộp ngay trên kênh của tỉnh và lưu bằng chứng nộp; không tự đoán mức phạt hay khả năng được miễn phạt. Hỏi Sở Nội vụ nơi đặt trụ sở về cách nộp bổ sung.

## Không có trong bảng

Hạn khai thuế tháng hoặc quý, quyết toán TNDN và TNCN năm 2026, nộp báo cáo tài chính năm 2026, hóa đơn điện tử: kiểm theo văn bản quản lý thuế hiện hành và lịch trên cổng thuế. Môn bài đã chấm dứt thu từ 01/01/2026 (NQ 198/2025), nhưng nợ môn bài trước 2026 vẫn phải xử lý.
