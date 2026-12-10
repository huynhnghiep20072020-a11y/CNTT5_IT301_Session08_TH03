PAGE_SIZE = 3


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    """Danh sách liên kết đơn có head, tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Có sẵn. Chuỗi dạng "A -> B -> None"."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def count(self):
        """Số node, đếm bằng cách duyệt từ head."""
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def add_last(self, value):
        """Thêm value vào cuối (sau tail)."""
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def get(self, index):
        """Giá trị của node thứ index (đếm từ 0); ngoài 0..count()-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")
        current = self.head
        pos = 0
        while current is not None and pos < index:
            current = current.next
            pos += 1
        if current is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        return current.value

    def insert_at(self, index, value):
        """Chèn value để nó đứng ở chỉ số index (0 là trước head, count() là sau tail); ngoài 0..count() báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")
        if index == 0:
            # Chèn vào đầu danh sách; nếu đang rỗng thì cập nhật luôn tail
            new_node = Node(value, self.head)
            self.head = new_node
            if self.tail is None:
                self.tail = new_node
            return

        # Tìm node đứng ngay trước vị trí chèn (chỉ số index - 1)
        prev = self.head
        pos = 0
        while prev is not None and pos < index - 1:
            prev = prev.next
            pos += 1
        if prev is None:
            raise IndexError("Chỉ số ngoài phạm vi")

        new_node = Node(value, prev.next)
        prev.next = new_node
        # Nếu chèn ngay sau tail cũ thì cập nhật tail sang node mới
        if new_node.next is None:
            self.tail = new_node

    def remove_at(self, index):
        """Xóa node ở chỉ số index, trả về giá trị; ngoài 0..count()-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0 or self.head is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        if index == 0:
            removed_value = self.head.value
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            return removed_value

        # Tìm node đứng ngay trước node cần xóa
        prev = self.head
        pos = 0
        while prev.next is not None and pos < index - 1:
            prev = prev.next
            pos += 1
        if prev.next is None:
            raise IndexError("Chỉ số ngoài phạm vi")

        removed_node = prev.next
        prev.next = removed_node.next
        # Nếu vừa xóa tail thì lùi tail về prev
        if prev.next is None:
            self.tail = prev
        return removed_node.value


def make_list():
    """Có sẵn. Danh sách mẫu KH101 đến KH105."""
    customers = PreorderList()
    for k in range(101, 106):
        customers.add_last("KH%d" % k)
    return customers


def check_code(customers, text):
    """Mã khách viết hoa, bỏ khoảng trắng; sai dạng báo ValueError("Mã khách phải có dạng KH và 3 chữ số"),
    đã có báo ValueError("Khách <mã> đã có trong danh sách")."""
    code = text.strip().upper()
    digits = code[2:]
    if len(code) != 5 or code[:2] != "KH" or not (digits.isascii() and digits.isdigit()):
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")

    current = customers.head
    while current is not None:
        if current.value == code:
            raise ValueError(f"Khách {code} đã có trong danh sách")
        current = current.next
    return code


def parse_position(text, largest):
    """Vị trí (số nguyên 1..largest). Không phải số nguyên: ValueError("Vị trí phải là số nguyên");
    ngoài khoảng: ValueError("Vị trí phải từ 1 đến <largest>")."""
    raw = text.strip()
    try:
        pos = int(raw)
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")
    if pos < 1 or pos > largest:
        raise ValueError(f"Vị trí phải từ 1 đến {largest}")
    return pos


def deposit(customers, text):
    """Khách đặt cọc: thêm vào cuối; trả về (mã, vị trí)."""
    code = check_code(customers, text)
    customers.add_last(code)
    return code, customers.count()


def prioritize(customers, text, position_text):
    """Chèn khách ưu tiên vào vị trí 1..count()+1; trả về (mã, vị trí). Kiểm tra mã trước, vị trí sau."""
    code = check_code(customers, text)
    pos = parse_position(position_text, customers.count() + 1)
    customers.insert_at(pos - 1, code)
    return code, pos


def cancel_at(customers, position_text):
    """Hủy suất ở vị trí 1..count(); trả về (mã, vị trí). Danh sách rỗng báo ValueError("Danh sách đặt cọc đang trống")."""
    total = customers.count()
    if total == 0:
        raise ValueError("Danh sách đặt cọc đang trống")
    pos = parse_position(position_text, total)
    code = customers.remove_at(pos - 1)
    return code, pos


def page(customers, start_text):
    """Tối đa PAGE_SIZE khách từ vị trí start (1..count()): list các cặp (vị trí, mã)."""
    total = customers.count()
    if total == 0:
        raise ValueError("Danh sách đặt cọc đang trống")
    start = parse_position(start_text, total)

    # Đi tới node bắt đầu rồi lấy tối đa PAGE_SIZE node kế tiếp trong một lượt
    current = customers.head
    pos = 1
    while current is not None and pos < start:
        current = current.next
        pos += 1

    items = []
    while current is not None and len(items) < PAGE_SIZE:
        items.append((pos, current.value))
        current = current.next
        pos += 1
    return items
