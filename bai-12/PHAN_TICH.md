
# PHÂN TÍCH BÀI 12 – RECENTLY VIEWED

## 1. Phân tích Input / Output

### 1.1. __init__(limit)

- Input: limit, kiểu int.
- Điều kiện: limit phải là số nguyên dương.
- Output: khởi tạo deque rỗng với maxlen = limit.
- Trường hợp limit = 0, -1, 2.5 hoặc "3":
  - Báo ValueError("Giới hạn phải là số nguyên dương").
- Sử dụng type(limit) is not int để loại cả giá trị True và False.

### 1.2. view(product)

- Input: product, kiểu str.
- Xử lý:
  - strip(): bỏ khoảng trắng hai đầu.
  - upper(): chuyển mã thành chữ in hoa.
- Output: không trả về giá trị.
- Nếu mã rỗng: bỏ qua, không thay đổi danh sách.
- Nếu mã chưa tồn tại: thêm vào đầu deque.
- Nếu mã đã tồn tại: xóa vị trí cũ rồi thêm vào đầu.
- Nếu deque đầy: tự động loại bỏ sản phẩm cũ nhất ở cuối.

### 1.3. items()

- Input: không có.
- Output: list chứa mã sản phẩm theo thứ tự mới nhất trước.
- Không làm thay đổi deque gốc.

### 1.4. set_limit(limit)

- Input: limit, kiểu int.
- Điều kiện: limit phải là số nguyên dương.
- Output: không trả về giá trị.
- Nếu giảm giới hạn: chỉ giữ các sản phẩm mới nhất.
- Nếu tăng giới hạn: giữ nguyên danh sách hiện có.
- Nếu giới hạn không hợp lệ: báo ValueError và không thay đổi danh sách.

### 1.5. clear()

- Input: không có.
- Output: không trả về giá trị.
- Xóa toàn bộ lịch sử xem.
- Deque vẫn giữ nguyên maxlen hiện tại.

---

## 2. Thiết kế giải pháp

### 2.1. Chọn cấu trúc dữ liệu

Sử dụng collections.deque(maxlen=N).

Quy ước:
- Đầu trái (left): sản phẩm mới nhất.
- Đầu phải (right): sản phẩm cũ nhất.

Sử dụng appendleft(product) để thêm sản phẩm mới.

Khi deque đầy, appendleft() tự động loại bỏ phần tử bên phải. Đây chính là sản phẩm cũ nhất nên phù hợp yêu cầu.

Nếu sử dụng append() ở bên phải, khi đầy deque sẽ loại bỏ phần tử bên trái. Điều này sẽ làm mất sản phẩm mới nhất, không đúng yêu cầu.

### 2.2. Xử lý sản phẩm đã tồn tại

Khi khách xem lại sản phẩm:

1. Chuẩn hóa mã sản phẩm.
2. Kiểm tra sản phẩm có trong deque không.
3. Nếu có, dùng remove() xóa vị trí cũ.
4. Dùng appendleft() đưa sản phẩm lên đầu.

Ví dụ:

Giới hạn = 3.

Ban đầu:
[SP04, SP03, SP02]

Khách xem lại SP02:

- Tìm thấy SP02.
- Xóa SP02 ở vị trí cũ.
- Thêm SP02 vào đầu.

Kết quả:
[SP02, SP04, SP03]

Như vậy không có sản phẩm trùng và thứ tự luôn chính xác.

### 2.3. Thay đổi giới hạn

Thuộc tính maxlen của deque không thể thay đổi trực tiếp sau khi tạo.

Vì vậy, set_limit() thực hiện:

1. Kiểm tra giới hạn mới.
2. Chuyển deque hiện tại thành list.
3. Lấy limit phần tử đầu tiên (các sản phẩm mới nhất).
4. Tạo deque mới với maxlen bằng giới hạn mới.

Ví dụ:

Ban đầu:
[SP04, SP03, SP02, SP01]

Giảm giới hạn từ 4 xuống 2:

[SP04, SP03]

Tăng giới hạn từ 2 lên 3:

[SP04, SP03]

Danh sách chưa tự tăng độ dài. Khi xem sản phẩm mới, nó mới tăng lên.

### 2.4. Kiểm tra sản phẩm đã tồn tại

Biểu thức:

product in self._items

Phải duyệt deque để tìm sản phẩm cần kiểm tra.

Trường hợp tốt nhất: O(1) nếu tìm thấy ngay đầu deque.

Trường hợp xấu nhất: O(N) nếu phải duyệt toàn bộ deque.

Test sử dụng giới hạn 20 cho 200.000 lượt xem vì N nhỏ, số phép so sánh tối đa cho mỗi lượt xem bị giới hạn. Do đó, tổng công việc vẫn phù hợp với yêu cầu hiệu năng.

---

## 3. So sánh deque và list

### Dùng list

- insert(0, product): phải dịch chuyển các phần tử.
- pop(0): cũng phải dịch chuyển các phần tử.
- Hai thao tác đều có độ phức tạp O(N).

### Dùng deque

- appendleft(): O(1).
- pop(): O(1).
- remove(): O(N).
- Kiểm tra phần tử: O(N).

Deque phù hợp hơn vì thao tác thêm và xóa ở hai đầu có chi phí O(1), không phải dịch chuyển toàn bộ phần tử như list.

---

## 4. Bộ dữ liệu thử

Giới hạn ban đầu: 3.

| STT | Thao tác đầu vào | Kết quả mong đợi |
|---|---|---|
| 1 | Xem SP01 | [SP01] |
| 2 | Xem sp02 | [SP02, SP01] |
| 3 | Xem " SP03 " | [SP03, SP02, SP01] |
| 4 | Xem SP04 | [SP04, SP03, SP02] |
| 5 | Xem SP02 | [SP02, SP04, SP03] |
| 6 | Xem "   " | [SP02, SP04, SP03] |
| 7 | Giảm giới hạn xuống 2 | [SP02, SP04] |
| 8 | Tăng giới hạn lên 5, xem SP09 | [SP09, SP02, SP04] |

### Kiểm tra giới hạn 1

- Tạo RecentlyViewed(1).
- Xem SP01.
- Xem SP02.
- Kết quả: [SP02].

### Kiểm tra giới hạn sai

Các giá trị: 0, -1, 2.5, "3".

Kết quả mong đợi:
- Đều phát sinh ValueError.
- Danh sách cũ không thay đổi khi set_limit() thất bại.

### Kiểm tra hiệu năng

- Thực hiện 200.000 lượt xem.
- Giới hạn: 20.
- Kết quả mong đợi: danh sách có tối đa 20 sản phẩm, không có mã trùng và thời gian dưới 2 giây.

### Kết quả chạy thực tế

Chạy lệnh:

    python xem_gan_day.py

Và:

    pytest -q

Đối chiếu kết quả chạy với bảng kết quả mong đợi ở trên. Điền kết quả thực tế sau khi chạy chương trình.

---

## 5. Phân tích độ phức tạp Big-O

Gọi N là giới hạn tối đa của deque.

| Phương thức | Độ phức tạp | Giải thích |
|---|---|---|
| __init__() | O(1) | Tạo deque rỗng |
| view() | O(N) | Kiểm tra và xóa sản phẩm trùng |
| items() | O(N) | Sao chép deque sang list |
| set_limit() | O(N) | Sao chép và tạo deque mới |
| clear() | O(N) | Xóa các phần tử hiện có |

Trong view():

- strip() và upper(): O(L), với L là độ dài mã sản phẩm.
- Kiểm tra trùng: O(N).
- remove(): O(N).
- appendleft(): O(1).

Vì vậy, độ phức tạp tổng quát của view() là O(N + L).

Với mã sản phẩm có độ dài nhỏ và N mặc định bằng 20, thuật toán đáp ứng tốt yêu cầu xử lý nhiều lượt xem.

---

## 6. Kết luận

Giải pháp sử dụng collections.deque(maxlen=N), đặt sản phẩm mới nhất ở đầu trái và sản phẩm cũ nhất ở đầu phải.

Giải pháp đáp ứng:
- Không lưu sản phẩm trùng.
- Chuẩn hóa mã sản phẩm.
- Tự loại bỏ sản phẩm cũ nhất khi đầy.
- Hỗ trợ thay đổi giới hạn.
- Hỗ trợ xóa lịch sử.
- Giữ hiệu năng phù hợp khi giới hạn nhỏ.
