
# PHÂN TÍCH BÀI 13 – THEO DÕI GIÁ

## 1. Phân tích Input / Output

### 1.1. wait_days_v1(prices)

- Input: prices, kiểu list chứa các giá sản phẩm theo ngày.
- Output: list số nguyên, biểu thị số ngày chờ tới ngày gần nhất có giá thấp hơn.
- Nếu không tìm được ngày có giá thấp hơn: trả về 0.
- Không thay đổi list prices.
- Độ phức tạp: O(n²).

### 1.2. wait_days_v2(prices)

- Input: prices, kiểu list chứa các giá sản phẩm theo ngày.
- Output: list số nguyên, giống kết quả của wait_days_v1().
- Sử dụng Monotonic Stack để tìm ngày có giá thấp hơn gần nhất.
- Không thay đổi list prices.
- Độ phức tạp: O(n).

### 1.3. wait_message(prices, day)

- Input:
  - prices: list giá sản phẩm.
  - day: số nguyên, ngày bắt đầu từ 1.
- Output: chuỗi thông báo.
- Nếu ngày hợp lệ và có giá thấp hơn:
  - Thông báo số ngày chờ, ngày có giá thấp hơn và giá tương ứng.
- Nếu không có ngày nào rẻ hơn:
  - Thông báo chưa có ngày nào sau đó rẻ hơn.
- Nếu day nhỏ hơn 1, lớn hơn số ngày hoặc không phải số nguyên:
  - Trả về "Ngày không hợp lệ.".
- Sử dụng wait_days_v2() để đảm bảo hiệu năng O(n).

---

## 2. Đề xuất các giải pháp

### 2.1. Giải pháp 1 – Brute Force (Dò tìm trực tiếp)

Ý tưởng:

Với mỗi ngày i, duyệt tất cả các ngày phía sau để tìm ngày đầu tiên có giá thấp hơn giá hiện tại.

Nếu tìm thấy, lấy hiệu hai chỉ số để tính số ngày chờ. Nếu duyệt hết mà không tìm thấy thì kết quả bằng 0.

Mã giả:

    Tạo result gồm n phần tử bằng 0

    FOR i từ 0 đến n - 1:
        FOR j từ i + 1 đến n - 1:
            IF prices[j] < prices[i]:
                result[i] = j - i
                BREAK

    RETURN result

Độ phức tạp:
- Thời gian: O(n²).
- Bộ nhớ phụ: O(n).

Ưu điểm:
- Dễ hiểu.
- Dễ triển khai.
- Phù hợp dữ liệu nhỏ.

Nhược điểm:
- Phải dò lại nhiều phần tử.
- Rất chậm khi giá tăng dần và lịch sử dài.

### 2.2. Giải pháp 2 – Monotonic Stack

Ý tưởng:

Duyệt danh sách giá từ phải sang trái. Stack lưu chỉ số những ngày có khả năng là ngày giảm giá gần nhất.

Với mỗi ngày, loại bỏ các chỉ số có giá lớn hơn hoặc bằng giá hiện tại. Nếu stack còn phần tử, đỉnh stack chính là ngày gần nhất có giá thấp hơn.

Mã giả:

    Tạo result gồm n phần tử bằng 0
    Tạo stack rỗng

    FOR i từ n - 1 về 0:

        WHILE stack không rỗng
              AND prices[stack[-1]] >= prices[i]:

            POP stack

        IF stack không rỗng:
            result[i] = stack[-1] - i

        PUSH i vào stack

    RETURN result

Độ phức tạp:
- Thời gian: O(n).
- Bộ nhớ phụ: O(n).

Ưu điểm:
- Xử lý dữ liệu lớn hiệu quả.
- Mỗi chỉ số chỉ được thêm và xóa khỏi stack tối đa một lần.

Nhược điểm:
- Cần hiểu cách hoạt động của stack đơn điệu.
- Khó hiểu hơn giải pháp dò trực tiếp.

---

## 3. Chạy tay hai giải pháp

Dữ liệu đầu vào:

    prices = [129, 125, 135, 140, 119, 119, 139, 99]

Kết quả mong đợi:

    [1, 3, 2, 1, 3, 2, 1, 0]

### 3.1. Chạy tay giải pháp 1

Duyệt từng ngày và tìm giá thấp hơn đầu tiên.

| Ngày | Giá | Các giá được kiểm tra | Kết quả |
|---|---:|---|---:|
| 1 | 129 | 125 | 1 |
| 2 | 125 | 135, 140, 119 | 3 |
| 3 | 135 | 140, 119 | 2 |
| 4 | 140 | 119 | 1 |
| 5 | 119 | 119, 139, 99 | 3 |
| 6 | 119 | 139, 99 | 2 |
| 7 | 139 | 99 | 1 |
| 8 | 99 | Không còn ngày sau | 0 |

Tổng số phép so sánh giá: 13.

Kết quả:

    [1, 3, 2, 1, 3, 2, 1, 0]

### 3.2. Chạy tay giải pháp 2

Duyệt từ ngày 8 về ngày 1.

Stack lưu chỉ số ngày, bắt đầu từ 0.

| Ngày | Giá | Thao tác | Stack sau xử lý |
|---|---:|---|---|
| 8 | 99 | Thêm 7 | [7] |
| 7 | 139 | Thêm 6 | [7, 6] |
| 6 | 119 | Loại 6, thêm 5 | [7, 5] |
| 5 | 119 | Loại 5, thêm 4 | [7, 4] |
| 4 | 140 | Thêm 3 | [7, 4, 3] |
| 3 | 135 | Loại 3, thêm 2 | [7, 4, 2] |
| 2 | 125 | Loại 2, thêm 1 | [7, 4, 1] |
| 1 | 129 | Thêm 0 | [7, 4, 1, 0] |

Kết quả:

    [1, 3, 2, 1, 3, 2, 1, 0]

Tổng số phép so sánh giá trong điều kiện while: 11.

Lưu ý: Số phép so sánh trên tính cả lần so sánh thất bại cuối cùng khi stack còn phần tử, không tính phép kiểm tra stack rỗng.

---

## 4. Đo hiệu năng hai giải pháp

### 4.1. Phương pháp đo

Sử dụng thư viện timeit để đo thời gian thực thi.

Dữ liệu kiểm tra là giá tăng dần:

    prices = list(range(1, n + 1))

Đây là trường hợp xấu nhất của Brute Force vì mỗi ngày phải duyệt hết các ngày phía sau.

Sử dụng timeit.repeat():
- number = 1: mỗi lần đo chạy một lượt.
- repeat = 3: đo ba lần.
- Lấy thời gian nhỏ nhất để giảm ảnh hưởng của tác vụ nền.

### 4.2. Kết quả đo

Môi trường đo:
- Python: 3.13.5.
- Hệ điều hành: Linux.
- Kiến trúc: x86_64.

| Số mốc giá | V1 (giây) | V2 (giây) |
|---:|---:|---:|
| 5.000 | 0.412778 | 0.000443 |
| 10.000 | 1.708448 | 0.001119 |
| 20.000 | 6.890186 | 0.001865 |

Đây là số đo tham khảo trong môi trường chạy thử. Khi nộp bài cần đo lại trên máy cá nhân.

### 4.3. Đếm số phép so sánh

Đối với V1:

Với giá tăng dần, số phép so sánh là:

    (n - 1) + (n - 2) + ... + 1

    = n * (n - 1) / 2

Đối với V2:

Trong dữ liệu tăng dần, mỗi phần tử thực hiện tối đa một phép so sánh giá thất bại trong điều kiện while.

    Số phép so sánh = n - 1

Bảng thống kê:

| n | V1 | V2 |
|---:|---:|---:|
| 5.000 | 12.497.500 | 4.999 |
| 10.000 | 49.995.000 | 9.999 |
| 20.000 | 199.990.000 | 19.999 |

Có thể sử dụng biến comparison_count để đếm số phép so sánh trong phiên bản đo thử.

---

## 5. So sánh các giải pháp

| Tiêu chí | Brute Force | Monotonic Stack |
|---|---|---|
| Thời gian | O(n²) | O(n) |
| Bộ nhớ phụ | O(n) | O(n) |
| Thời gian tại n = 20.000 | 6.890186 giây | 0.001865 giây |
| Độ dễ đọc | Dễ | Trung bình |
| Dễ bảo trì | Dễ | Cần hiểu stack |
| Dữ liệu nhỏ | Phù hợp | Phù hợp |
| Dữ liệu lớn | Không phù hợp | Rất phù hợp |

### Lựa chọn giải pháp

Chọn Monotonic Stack cho wait_message().

Lý do:

1. Lịch sử giá có thể dài tới 200.000 mốc.
2. Hệ thống phải xử lý hàng triệu sản phẩm.
3. Brute Force có độ phức tạp O(n²), không phù hợp với dữ liệu lớn.
4. Monotonic Stack có độ phức tạp O(n), hiệu quả hơn đáng kể.
5. Kết quả đo thực tế cho thấy V2 nhanh hơn nhiều lần so với V1.

V1 vẫn được giữ lại để kiểm tra kết quả của V2 trên các dữ liệu nhỏ và ngẫu nhiên.

---

## 6. Kiểm tra Edge Cases

| STT | Input | Kết quả mong đợi |
|---|---|---|
| 1 | [5, 5, 5] | [0, 0, 0] |
| 2 | [5, 5, 4] | [2, 1, 0] |
| 3 | [1, 2, 3, 4] | [0, 0, 0, 0] |
| 4 | [4, 3, 2, 1] | [1, 1, 1, 0] |
| 5 | [] | [] |
| 6 | [0] | [0] |
| 7 | [3, 2, 1], day = 0 | Ngày không hợp lệ. |
| 8 | [3, 2, 1], day = 4 | Ngày không hợp lệ. |

### Kiểm tra hiệu năng

- Tạo 200.000 mốc giá tăng dần.
- Gọi wait_message(prices, 1).
- Sử dụng V2.
- Kết quả mong đợi: ngày đầu chưa có ngày nào sau đó rẻ hơn.
- Thời gian xử lý dưới 1 giây.

### Kết quả chạy thực tế

Chạy:

    python cho_giam_gia.py

Và:

    pytest -q

Đối chiếu kết quả thực tế với kết quả mong đợi. Ghi lại kết quả sau khi chạy trên máy cá nhân.

---

## 7. Kết luận

Bài toán tìm ngày gần nhất có giá thấp hơn được giải quyết bằng hai phương pháp:

- Brute Force: dễ hiểu nhưng có độ phức tạp O(n²).
- Monotonic Stack: sử dụng ngăn xếp đơn điệu, có độ phức tạp O(n).

Lựa chọn Monotonic Stack vì:
- Tốc độ xử lý tốt.
- Phù hợp lịch sử giá lớn.
- Không làm thay đổi dữ liệu đầu vào.
- Xử lý đúng trường hợp giá bằng nhau.
- Đáp ứng yêu cầu xử lý 200.000 mốc giá trong thời gian ngắn.
