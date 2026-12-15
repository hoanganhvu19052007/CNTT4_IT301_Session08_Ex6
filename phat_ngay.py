"""Tính năng "Phát ngay": chuyển một bài lên đầu danh sách phát."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class Playlist:
    def __init__(self):
        self.head = None  # bài sẽ phát đầu tiên
        self.tail = None  # bài cuối danh sách
        self.size = 0  # số bài trong danh sách

    def add_first(self, value):
        # Cho sẵn, đã đúng
        node = Node(value, self.head)
        self.head = node
        if self.tail is None:
            self.tail = node
        self.size += 1

    def add_last(self, value):
        # Cho sẵn, đã đúng
        node = Node(value)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def find(self, value):
        # Cho sẵn, đã đúng: vị trí của value, không có thì None
        position = 0
        current = self.head
        while current is not None:
            if current.value == value:
                return position
            current = current.next
            position += 1
        return None

    def to_text(self):
        # Cho sẵn, đã đúng
        parts = []
        current = self.head
        while current is not None:
            parts.append(current.value)
            current = current.next
        return " -> ".join(parts + ["None"])


def play_now(playlist, code):
    # 1. Danh sách rỗng
    if playlist.head is None:
        return False
    # 2. Bài đã ở đầu
    if playlist.head.value == code:
        return True
    # 3. Tìm node cần chuyển lên đầu
    pre = playlist.head
    current = playlist.head.next
    while current is not None:
        if current.value == code:
            break
        pre = current
        current = current.next
    # 4. Không tìm thấy bài
    if current is None:
        return False
    # 5. Nếu node cần chuyển là node cuối
    if current == playlist.tail:
        playlist.tail = pre
    # 6. Gỡ node khỏi vị trí cũ
    pre.next = current.next
    playlist.size -= 1
    # 7. Đưa node lên đầu
    current.next = playlist.head
    playlist.head = current
    playlist.size += 1
    return True


if __name__ == "__main__":
    playlist = Playlist()
    for code in ["ZM001", "ZM002", "ZM003", "ZM004"]:
        playlist.add_last(code)
    print("Phát ngay ZM003:", play_now(playlist, "ZM003"))
    print("Danh sách phát:", playlist.to_text(), "| số bài:", playlist.size)
    print("Phát ngay ZM004:", play_now(playlist, "ZM004"))
    print("Danh sách phát:", playlist.to_text(), "| bài cuối:", playlist.tail.value)
    print("Phát ngay ZM004 lần nữa:", play_now(playlist, "ZM004"))
    print("Phát ngay ZM999:", play_now(playlist, "ZM999"))
    playlist.add_last("ZM005")
    print("Danh sách phát:", playlist.to_text(), "| số bài:", playlist.size)

    # Danh sách mới tạo, chưa có bài nào
    empty = Playlist()
    print("Phát ngay trên danh sách mới:", play_now(empty, "ZM001"))