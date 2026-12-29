# Thiết kế báo cáo vé Galaxy Cinema

Bài làm có sử dụng Codex. Đề ghi AI-0.

| Mục | Đầu vào và kết quả |
|---|---|
| Xem | In số vé từng ngày theo thứ tự, rồi in số ngày. Dữ liệu rỗng có 0 ngày. |
| Tổng | Nhập a và b trong phạm vi, in tổng cả hai đầu. Nếu a = b thì chỉ in vé ngày đó. |
| Trung bình | Nhập a và b, chia tổng cho b − a + 1, in một chữ số thập phân. |
| Thêm | Nhận số nguyên 0–100.000, nối ngày và in ngày mới. Giá trị 0 hợp lệ. |
| Thoát | In tổng vé và số ngày. |

Dựng prefix một lần khi khởi động. Đọc lựa chọn, kiểm tra đầu vào, thực hiện rồi quay lại menu. Ngày ngoài phạm vi hoặc khoảng ngược được báo lỗi. Nếu số vé sai, cả hai danh sách giữ nguyên. Ngày mới dùng được ngay trong truy vấn tiếp theo.

| Ngày | Vé trong ngày | prefix tại chỉ số ngày |
|---|---:|---:|
| 0 | — | 0 |
| 1 | 120 | 120 |
| 2 | 95 | 215 |
| 3 | 80 | 295 |
| 4 | 150 | 445 |
| 5 | 210 | 655 |
| 6 | 340 | 995 |
| 7 | 310 | 1305 |
| 8 | 130 | 1435 |
| 9 | 90 | 1525 |
| 10 | 85 | 1610 |
| 11 | 160 | 1770 |
| 12 | 230 | 2000 |
| 13 | 360 | 2360 |
| 14 | 330 | 2690 |

prefix[b] chứa tất cả vé đến hết ngày b. Trừ prefix[a − 1] để bỏ các ngày trước a. Nếu trừ prefix[a] thì mất cả ngày a.

- Ngày 5–7 cho 1305 − 445 = 860.
- Ngày 7–7 cho 1305 − 995 = 310.
- Thêm ngày mới chỉ cần nối prefix[-1] + số vé mới. Nếu sửa ngày cũ d, cộng chênh lệch vào các ô prefix từ d đến cuối, chi phí O(n − d + 1).

Cộng trực tiếp trên 300.000 ngày cho 200.000 câu hỏi toàn kỳ cần khoảng 60 tỷ phép cộng. Mảng cộng dồn dùng 300.000 phép cộng lúc dựng và 200.000 phép trừ cho các truy vấn tổng. Dựng mảng O(n) thời gian và bộ nhớ. Truy vấn O(1). Nối ngày O(1) khấu hao.

Bộ kiểm tra của đề đạt 4/4 mục.
