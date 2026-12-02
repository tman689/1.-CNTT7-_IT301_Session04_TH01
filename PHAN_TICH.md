# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| :--- | :--- | :--- | :--- |
| Chức năng 1: Xem lịch sử và điểm | Không nhập thêm (đọc `bills` hiện tại) | Từng dòng `<stt>. <tiền_định_dạng>`, sau đó `Điểm: <p> - Hạng: <hạng>` | Lịch sử rỗng: `Chưa có hóa đơn nào.` |
| Chức năng 2: Thêm hóa đơn | Chuỗi số tiền (`str`), hợp lệ là số nguyên từ `1.000` đến `5.000.000` | `Đã thêm hóa đơn <tiền>. Điểm mới: <p>.` | Số tiền ngoài `1.000–5.000.000` hoặc không phải số nguyên: `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000` (giữ nguyên `bills`) |
| Chức năng 3: Đếm hóa đơn lớn | Chuỗi ngưỡng (`str`), hợp lệ là số nguyên dương (`>= 1`) | `Có <k> hóa đơn từ <ngưỡng> trở lên.` (tính cả bằng ngưỡng) | Ngưỡng không phải số nguyên dương: `Lỗi: Ngưỡng phải là số nguyên dương` |
| Chức năng 4: Hóa đơn lớn nhất | Không nhập thêm (đọc `bills` hiện tại) | `Hóa đơn lớn nhất: <tiền>` | Lịch sử rỗng: `Chưa có hóa đơn nào.` |
| Chức năng 5: Thoát | Chọn `5` trên menu | `Cảm ơn quý khách. Hẹn gặp lại!` và thoát chương trình | Nhập sai lựa chọn menu (khác `1`–`5`): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hỏi lại |

## 2. Luồng chương trình

1. Khởi tạo `bills = make_bills()` chứa bản sao của `SAMPLE_BILLS`.
2. Bắt đầu vòng lặp menu chính:
   - Gọi `show_menu()` để in danh sách chức năng `1` đến `5`.
   - Đọc lựa chọn từ bàn phím (`Chọn chức năng (1-5): `), loại bỏ khoảng trắng đầu/cuối.
   - Nếu lựa chọn là `"1"`: gọi `show_history(bills)`. Nếu `bills` rỗng thì in `Chưa có hóa đơn nào.`; ngược lại in từng hóa đơn theo số thứ tự từ `1`, tính `points = total_points(bills)` và in `Điểm: <points> - Hạng: <tier(points)>`.
   - Nếu lựa chọn là `"2"`: đọc chuỗi số tiền (`Số tiền hóa đơn (đồng): `). Gọi `add_bill(bills, raw_amount)`. Nếu hợp lệ, appends vào cuối `bills`, tính `total_points(bills)` và in `Đã thêm hóa đơn <tiền>. Điểm mới: <p>.`. Nếu `ValueError`, in `Lỗi: <thông báo>` mà không sửa `bills`.
   - Nếu lựa chọn là `"3"`: gọi `count_menu(bills)`. Đọc chuỗi ngưỡng (`Ngưỡng (đồng): `). Kiểm tra số nguyên dương; nếu sai in `Lỗi: Ngưỡng phải là số nguyên dương`; nếu đúng gọi `count_big(bills, threshold)` và in `Có <k> hóa đơn từ <ngưỡng> trở lên.`.
   - Nếu lựa chọn là `"4"`: gọi `largest(bills)`. Nếu kết quả là `None` thì in `Chưa có hóa đơn nào.`; ngược lại in `Hóa đơn lớn nhất: <money(max_bill)>`.
   - Nếu lựa chọn là `"5"`: in `Cảm ơn quý khách. Hẹn gặp lại!` và `break` khỏi vòng lặp.
   - Các trường hợp khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại đầu vòng lặp.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
| :--- | :--- | :--- | :--- |
| `total_points` | `bills` rỗng (`not bills`): trả về `0`. | Tính điểm phần tử đầu `bills[0] // 10000` cộng với `total_points(bills[1:])`. | Mỗi lời gọi đệ quy cắt bỏ phần tử đầu (`bills[1:]`), độ dài danh sách giảm `1` sau mỗi bước cho đến khi rỗng (`len == 0`). |
| `count_big` | `bills` rỗng (`not bills`): trả về `0`. | Cộng `1` nếu `bills[0] >= threshold` (ngược lại `0`) với `count_big(bills[1:], threshold)`. | Kích thước `bills[1:]` giảm dần `1` ở mỗi lời gọi nên chắc chắn chạm danh sách rỗng sau `len(bills)` bước. |
| `largest` | `bills` rỗng (`not bills`): trả về `None`; `len(bills) == 1`: trả về `bills[0]`. | Gọi `rest_max = largest(bills[1:])` rồi so sánh `bills[0]` với `rest_max`, trả về giá trị lớn hơn. | Mỗi bước thu hẹp danh sách còn `bills[1:]` (giảm 1 phần tử) cho đến khi còn 1 phần tử hoặc rỗng. |

### Chuỗi lời gọi của `total_points([45000, 120000, 59000])`

```text
total_points([45000, 120000, 59000])
  -> 4 + total_points([120000, 59000])
       -> 12 + total_points([59000])
            -> 5 + total_points([])
                 -> 0
            <- 5 + 0 = 5
       <- 12 + 5 = 17
  <- 4 + 17 = 21