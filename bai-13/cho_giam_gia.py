
def money(amount):
    """
    Định dạng giá tiền có dấu chấm phân cách hàng nghìn.
    Ví dụ: 135000 -> 135.000đ
    """
    return f"{amount:,}".replace(",", ".") + "đ"


def wait_days_v1(prices):
    """
    Giải pháp 1: Dò tìm trực tiếp.

    Với mỗi ngày, duyệt các ngày phía sau để tìm giá thấp hơn đầu tiên.
    Thời gian: O(n^2).
    Bộ nhớ phụ: O(n) cho danh sách kết quả.
    """
    n = len(prices)
    result = [0] * n

    for i in range(n):
        for j in range(i + 1, n):
            if prices[j] < prices[i]:
                result[i] = j - i
                break

    return result


def wait_days_v2(prices):
    """
    Giải pháp 2: Sử dụng Monotonic Stack.

    Duyệt từ phải sang trái, loại bỏ các ngày có giá lớn hơn
    hoặc bằng giá hiện tại. Đỉnh stack là ngày gần nhất có giá thấp hơn.

    Thời gian: O(n).
    Bộ nhớ phụ: O(n).
    """
    n = len(prices)
    result = [0] * n
    stack = []

    for i in range(n - 1, -1, -1):

        # Loại bỏ những ngày không thể là kết quả.
        while stack and prices[stack[-1]] >= prices[i]:
            stack.pop()

        # Nếu stack còn phần tử, đó là ngày gần nhất có giá thấp hơn.
        if stack:
            result[i] = stack[-1] - i

        # Lưu chỉ số ngày hiện tại.
        stack.append(i)

    return result


def wait_message(prices, day):
    """
    Sử dụng Monotonic Stack thông qua wait_days_v2.

    Thời gian: O(n) để tính toàn bộ kết quả.
    Bộ nhớ phụ: O(n).
    """
    if type(day) is not int or day < 1 or day > len(prices):
        return "Ngày không hợp lệ."

    result = wait_days_v2(prices)

    wait = result[day - 1]
    current_price = money(prices[day - 1])

    if wait == 0:
        return (
            f"Ngày {day} ({current_price}): "
            "chưa có ngày nào sau đó rẻ hơn."
        )

    cheaper_day = day + wait
    cheaper_price = money(prices[cheaper_day - 1])

    return (
        f"Ngày {day} ({current_price}): "
        f"giá thấp hơn sau {wait} ngày "
        f"(ngày {cheaper_day}, {cheaper_price})."
    )
