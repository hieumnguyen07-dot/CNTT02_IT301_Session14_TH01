# Phân tích và thiết kế: thẻ thành viên WinMart

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Thông báo lỗi trong các bẫy |
| --- | --- | --- | --- |
| Tra điểm (find_member) | members (dict), text (str) | Trả về điểm (int); CLI in Thành viên <số>: <điểm> điểm | Sai định dạng SĐT: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0; chưa đăng ký / đã hủy: Không có thành viên <số> |
| Đăng ký (register) | members (dict), text (str) | Trả về SĐT chuẩn hóa (str), lưu 0 điểm; CLI in Đã đăng ký <số>, điểm: 0 | Sai định dạng SĐT: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0; trùng SĐT (kể cả khác dấu cách/dấu chấm): Số điện thoại đã là thành viên |
| Tích điểm (add_points) | members (dict), text (str), amount_text (str) | Trả về (điểm_cộng, tổng\_điểm); CLI in Cộng <điểm> điểm. Tổng: <tổng> điểm | Sai SĐT / không tồn tại / đã hủy như trên; tiền < 1000, âm, thập phân, chữ, rỗng: Số tiền phải là số nguyên từ 1000 trở lên |
| Đổi điểm (redeem) | members (dict), text (str), points_text (str) | Trả về điểm còn lại (int); CLI in Đổi điểm thành công. Còn lại: <điểm> điểm | Sai SĐT / không tồn tại / đã hủy như trên; điểm <= 0 hoặc không phải số nguyên: Số điểm đổi phải là số nguyên dương; vượt số dư: Không đủ điểm (hiện có <điểm>) |
| Hủy thẻ (cancel) | members (dict), text (str) | Xóa khóa khỏi dict, trả về điểm bị hủy; CLI in Đã hủy thẻ <số> (<điểm> điểm bị hủy) | Sai SĐT / không tồn tại / đã hủy: Không có thành viên <số> |
| Thoát (main - 6) | Lựa chọn 6 | CLI in Đang có <n> thành viên. Tạm biệt! và thoát vòng lặp | Lựa chọn khác 1-6: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6. |

## 2. Luồng chương trình

1. Khởi tạo members = make_members().
2. Vào vòng lặp while True:
   * Gọi show_menu() và đọc choice = input("Chọn chức năng (1-6): ").strip().
   * Nếu choice == "6": in số thành viên hiện tại và break.
   * Nếu choice không thuộc {"1", "2", "3", "4", "5"}: in thông báo lựa chọn không hợp lệ, quay lại menu.
   * Với 1–5: đọc tham số cần thiết, gọi hàm tương ứng trong the_thanh_vien.py bên trong khối try ... except ValueError as err:, in kết quả hoặc Lỗi: <err>. Không dừng chương trình khi có lỗi.

## 3. Dict hay list

* Độ phức tạp mỗi lần tra:
  * dict (hash table): trung bình O(1) (tính hash của khóa rồi truy cập trực tiếp bucket).
  * list (duyệt tuyến tính): O(n) (so sánh lần lượt từng phần tử).
* Ước lượng số phép so sánh cho 100.000 lần tra trên 200.000 thành viên:
  * dict: khoảng \~100.000 phép so sánh/tra cứu (trung bình \~1 bước/lần tra, không phụ thuộc vào n = 200.000).
  * list: trung bình 100.000 phép/lần (nếu trúng ở giữa) suy ra khoảng $10^{10}$ phép so sánh; trường hợp xấu nhất (không có / ở cuối) lên tới $2 \times 10^{10}$ phép so sánh.

## 4. Chuẩn hóa số điện thoại

* normalize_phone loại bỏ khoảng trắng và dấu chấm (ví dụ 0912 345 678 và 0912.345.678 đều thành 0912345678), sau đó check_phone kiểm tra đủ 10 chữ số và bắt đầu bằng 0.
* Nếu bỏ bước chuẩn hóa trước khi tra dict: cùng một khách hàng có thể bị coi là nhiều khóa khác nhau ("0912345678", "0912 345 678", "0912.345.678"), dẫn đến tra hụt điểm, tích/đổi sai thẻ, và đăng ký trùng thẻ cho cùng một người.
