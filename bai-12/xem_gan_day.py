
"""Mục "Sản phẩm đã xem gần đây" trên ứng dụng Tiki, dùng deque có giới hạn."""

from collections import deque


class RecentlyViewed:
    """Giữ tối đa limit sản phẩm đã xem gần nhất, mới nhất trước."""

    def __init__(self, limit):
        if type(limit) is not int or limit < 1:
            raise ValueError("Giới hạn phải là số nguyên dương")

        self._items = deque(maxlen=limit)

    def view(self, product):
        """Ghi nhận khách vừa xem sản phẩm."""

        # Chuẩn hóa mã sản phẩm.
        product = product.strip().upper()

        # Bỏ qua mã rỗng.
        if product == "":
            return

        # Nếu sản phẩm đã tồn tại thì xóa vị trí cũ.
        # deque.remove() có độ phức tạp O(N).
        if product in self._items:
            self._items.remove(product)

        # Đưa sản phẩm vừa xem lên đầu.
        # Nếu đầy, deque tự loại bỏ sản phẩm cũ nhất ở bên phải.
        self._items.appendleft(product)

    def items(self):
        """Trả về list mã sản phẩm, mới nhất trước."""
        return list(self._items)

    def set_limit(self, limit):
        """Đổi giới hạn; chỉ giữ các sản phẩm mới nhất."""

        if type(limit) is not int or limit < 1:
            raise ValueError("Giới hạn phải là số nguyên dương")

        # Giữ limit sản phẩm ở đầu deque.
        # Tạo deque mới vì maxlen không thể thay đổi trực tiếp.
        current_items = list(self._items)[:limit]
        self._items = deque(current_items, maxlen=limit)

    def clear(self):
        """Xóa toàn bộ lịch sử xem."""
        self._items.clear()


if __name__ == "__main__":
    history = RecentlyViewed(3)

    for product in ("SP01", "sp02", " SP03 ", "SP04", "SP02", "   "):
        history.view(product)
        print(f"Xem {product!r:9} -> {history.items()}")

    history.set_limit(2)
    print("Giới hạn 2:", history.items())

    history.set_limit(5)
    history.view("SP09")
    print("Giới hạn 5, xem SP09:", history.items())
