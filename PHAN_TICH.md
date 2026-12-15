# Phân tích lỗi: tính năng "Phát ngay"

## 1. Vì sao số bài thành 5 sau lần gọi đầu? Thiếu dòng nào?

* **Dòng làm `size` tăng:** `playlist.add_first(code)` ở cuối `play_now` gọi `add_first`, trong đó có `self.size += 1`. Còn đoạn gỡ node trong vòng `while` chỉ ngắt liên kết (`prev.next = prev.next.next`) và không giảm `size`. Vì vậy `size` lên 5 dù danh sách thực tế vẫn có 4 node.
* **Dòng còn thiếu:** thêm `playlist.size -= 1` ngay sau khi gỡ node khỏi vị trí cũ (trước khi gọi `add_first`). Hoặc chuyển thẳng node cũ lên đầu mà không đụng đến `size`.

## 2. Lần gọi thứ hai: `tail` trỏ tới đâu sau khi gỡ? Cần thêm lệnh gì?

* **Vị trí `tail`:** lúc này `ZM004` đang ở cuối danh sách, nên `playlist.tail` trỏ tới nó. Lệnh `prev.next = prev.next.next` chỉ cắt liên kết từ `ZM002` sang `ZM004` và không cập nhật `tail`. Kết quả là `tail` vẫn trỏ tới node `ZM004` cũ, node này đã bị tách khỏi danh sách.
* **Lệnh cần thêm:** trước khi gỡ, nếu node bị gỡ chính là `tail` thì lùi `tail` về node đứng trước (`prev`):
  ```python
  if prev.next == playlist.tail:
      playlist.tail = prev
  ```

## 3. Lần gọi thứ ba: vì sao có hai bài `ZM004`?

* **Vòng `while` có xét `head` không?** Không. Vòng lặp bắt đầu từ `prev = playlist.head` và kiểm tra `prev.next.value == code`, nên chỉ xét từ node thứ hai trở đi, bỏ qua `head`.
* **Nguyên nhân trùng bài:** lúc này `ZM004` đang nằm ngay ở `head`. Vì `head` bị bỏ qua, vòng lặp chạy hết danh sách mà không tìm thấy và không gỡ `ZM004` cũ. Chương trình vẫn chạy tiếp, gọi `playlist.add_first("ZM004")` và chèn thêm một node `ZM004` mới vào đầu, nên bài bị lặp.

## 4. Lần gọi với `ZM999`: vì sao vẫn thêm bài và trả `True`?

* **Vòng `while` kết thúc thế nào:** `ZM999` không có trong danh sách nên vòng lặp đi qua mọi node đến khi `prev` đứng ở node cuối (`prev.next` là `None`). Lúc đó điều kiện `prev.next is not None` sai và vòng lặp tự kết thúc.
* **Vì sao vẫn thêm và trả `True`:** hàm không có cờ hay kiểm tra nào để phân biệt vòng lặp dừng do tìm thấy bài (`break`) hay do duyệt hết. Vì thế code luôn chạy tiếp `playlist.add_first("ZM999")`, chèn nhầm một bài không tồn tại vào đầu, rồi luôn `return True`.

## 5. Vì sao `ZM005` không xuất hiện?

* Do lỗi ở lần gọi thứ hai (mục 2), `playlist.tail` vẫn trỏ vào node `ZM004` cũ đã bị tách khỏi danh sách chính.
* Khi gọi `playlist.add_last("ZM005")`, phương thức này gắn `ZM005` vào sau `self.tail`, tức sau node `ZM004` bị tách, chứ không gắn sau node cuối thực sự là `ZM002`.
* `size` vẫn tăng, nhưng `to_text()` duyệt từ `playlist.head` theo `.next` nên dừng ở `ZM002 -> None` và không bao giờ tới `ZM005`.

## 6. Vì sao danh sách rỗng báo `AttributeError`?

* Danh sách mới tạo (rỗng) có `playlist.head` là `None`.
* Dòng `prev = playlist.head` gán `prev = None`. Ngay sau đó `prev.next` truy cập `.next` trên `None`, gây `AttributeError: 'NoneType' object has no attribute 'next'`.

## 7. Các trường hợp `play_now` phải kiểm tra và giá trị trả về

Thứ tự kiểm tra hợp lý, từ trên xuống:

| Thứ tự | Trường hợp | Việc cần làm | Trả về |
|---|---|---|---|
| 1 | Danh sách rỗng (`head is None`) | Dừng ngay, không thao tác con trỏ | `False` |
| 2 | Bài đã ở đầu (`head.value == code`) | Giữ nguyên liên kết và thứ tự | `True` |
| 3 | Không có bài (`current is None` sau khi duyệt) | Giữ nguyên danh sách, không chèn bài mới | `False` |
| 4 | Bài ở cuối (`current == tail`) | Lùi `tail` về node đứng trước (`pre`), gỡ node khỏi cuối rồi đưa lên đầu | `True` |
| 5 | Bài ở giữa | Nối node đứng trước sang node đứng sau (`pre.next = current.next`), gỡ node rồi đưa lên đầu | `True` |

## 8. Big-O thời gian của `play_now`

* **Độ phức tạp:** $O(n)$, với $n$ là số bài trong danh sách phát.
* **Phần quyết định chi phí:** vòng `while` duyệt tuần tự từ đầu để tìm node có mã bằng `code`. Trường hợp xấu nhất (bài ở cuối hoặc không tồn tại) phải qua cả $n$ node, tức $O(n)$. Các thao tác còn lại (kiểm tra rỗng, kiểm tra `head`, cập nhật liên kết và `tail`) đều là $O(1)$.