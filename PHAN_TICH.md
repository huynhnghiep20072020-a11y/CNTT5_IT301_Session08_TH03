# Phân tích và thiết kế: đặt cọc CellphoneS

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (Xem danh sách — 2 cách) | Chọn cách xem (`str`: `"1"` hoặc `"2"`); cách `2` nhập thêm vị trí bắt đầu (`str` đổi sang `int` từ `1` đến `n`) | Cách `1`: in chuỗi `to_text()` và dòng `Tổng: <n> khách`. Cách `2`: in tối đa 3 dòng `<vị trí>. <mã>` (trang cuối ở vị trí `n - 1` chỉ in 2 khách) | Danh sách rỗng (cách `2`): `Lỗi: Danh sách đặt cọc đang trống`. Vị trí không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`. Ngoài `1..n`: `Lỗi: Vị trí phải từ 1 đến <n>`. Menu phụ sai: `Lựa chọn không hợp lệ.` |
| 2 (Khách đặt cọc) | Mã khách (`str`, chấp nhận chữ thường/thừa khoảng trắng) | Thêm vào cuối (cập nhật `tail`, nếu rỗng cập nhật cả `head`), in `Đã nhận cọc của <MÃ>, vị trí <pos>.` | Sai dạng (`KH` + 3 chữ số): `Lỗi: Mã khách phải có dạng KH và 3 chữ số`. Đã có: `Lỗi: Khách <MÃ> đã có trong danh sách`. Danh sách giữ nguyên khi lỗi |
| 3 (Chèn khách ưu tiên) | Mã khách (`str`), vị trí chèn (`str` -> `int` từ `1` đến `n + 1`) | Chèn vào đúng vị trí (cập nhật `head` nếu `pos = 1`, `tail` nếu `pos = n + 1` hoặc rỗng), in `Đã chèn <MÃ> vào vị trí <pos>.` | Kiểm tra mã trước vị trí: báo lỗi mã trước nếu cả hai cùng sai. Vị trí sai định dạng: `Lỗi: Vị trí phải là số nguyên`. Ngoài `1..n+1`: `Lỗi: Vị trí phải từ 1 đến <n+1>` |
| 4 (Hủy suất theo vị trí) | Vị trí hủy (`str` -> `int` từ `1` đến `n`) | Gỡ node ở vị trí đó (cập nhật `head` nếu hủy `1`, lùi `tail` nếu hủy `n`, cả hai về `None` nếu hủy node duy nhất), in `Đã hủy suất của <MÃ> (vị trí <pos>).` | Danh sách rỗng: `Lỗi: Danh sách đặt cọc đang trống`. Vị trí sai định dạng/ngoài `1..n`: báo đúng thông báo lỗi và giữ nguyên danh sách |
| Menu chính, menu phụ | Lựa chọn menu chính (`str`: `"1"`..`"5"`), menu phụ (`str`) | Thực thi chức năng tương ứng; chọn `"5"` in `Đã lưu danh sách đặt cọc. Tạm biệt!` và thoát | Menu chính ngoài `"1"`..`"5"`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` Menu phụ sai: `Lựa chọn không hợp lệ.` Chương trình không dừng vì lỗi |

## 2. Luồng chương trình

```text
Khởi tạo customers = make_list()

Lặp vô hạn:
    Hiển thị menu chính (1..5)
    Đọc choice = input("Chọn chức năng (1-5): ").strip()

    Nếu choice == "1":
        Hiển thị menu phụ (1: Toàn bộ, 2: Một trang 3 khách)
        Đọc sub_choice
        Nếu sub_choice == "1":
            In customers.to_text() và "Tổng: <customers.count()> khách"
        Ngược lại nếu sub_choice == "2":
            Đọc start_text -> gọi page(customers, start_text)
            Nếu lỗi -> in "Lỗi: <thông báo>"
            Ngược lại -> in từng cặp "<pos>. <code>"
        Ngược lại:
            In "Lựa chọn không hợp lệ."

    Ngược lại nếu choice == "2":
        Đọc code_text -> gọi deposit(customers, code_text)
        Nếu lỗi -> in "Lỗi: <thông báo>"
        Ngược lại -> in "Đã nhận cọc của <code>, vị trí <pos>."

    Ngược lại nếu choice == "3":
        Đọc code_text, position_text -> gọi prioritize(customers, code_text, position_text)
        (bên trong: check_code trước -> parse_position sau -> insert_at(pos - 1, code))
        Nếu lỗi -> in "Lỗi: <thông báo>"
        Ngược lại -> in "Đã chèn <code> vào vị trí <pos>."

    Ngược lại nếu choice == "4":
        Đọc position_text -> gọi cancel_at(customers, position_text)
        Nếu lỗi -> in "Lỗi: <thông báo>"
        Ngược lại -> in "Đã hủy suất của <code> (vị trí <pos>)."

    Ngược lại nếu choice == "5":
        In "Đã lưu danh sách đặt cọc. Tạm biệt!"
        Thoát vòng lặp

    Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Sơ đồ con trỏ khi chèn, hủy

### a) Chèn vào vị trí `1` (`index = 0`)
```text
Trước: head -> [A] -> [B] -> None       (tail -> [B])
Sau:   head -> [X] -> [A] -> [B] -> None (tail -> [B])
```
- **Con trỏ thay đổi:** `X.next = head` cũ; **`head` đổi** sang `X`. Nếu danh sách ban đầu rỗng (`head = tail = None`) thì **`tail` cũng đổi** sang `X`.

### b) Chèn vào giữa (ví dụ vị trí `3`, `index = 2`, sau `prev = B`)
```text
Trước: head -> [A] -> [B] ---------> [D] -> None (tail -> [D])
Sau:   head -> [A] -> [B] -> [C] -> [D] -> None  (tail -> [D])
```
- **Con trỏ thay đổi:** `C.next = B.next` (`D`), sau đó **`B.next` đổi** sang `C`. **`head` và `tail` không đổi.**

### c) Chèn vào vị trí `n + 1` (sau `tail`, ví dụ sau `D`)
```text
Trước: head -> ... -> [D] -> None        (tail -> [D])
Sau:   head -> ... -> [D] -> [E] -> None (tail -> [E])
```
- **Con trỏ thay đổi:** `E.next = None`, **`D.next` đổi** sang `E`, và vì `E.next is None` nên **`tail` đổi** sang `E`. (`head` không đổi nếu danh sách không rỗng.)

### d) Hủy vị trí `n` (xóa `tail`, ví dụ xóa `D` với `prev = C`)
```text
Trước: head -> [A] -> [B] -> [C] -> [D] -> None (tail -> [D])
Sau:   head -> [A] -> [B] -> [C] -> None        (tail -> [C])
```
- **Con trỏ thay đổi:** **`C.next` đổi** từ `D` thành `D.next` (`None`), và vì `C.next is None` nên **`tail` lùi về `C`**. (Nếu xóa node duy nhất ở vị trí `1` thì cả **`head` và `tail` đều về `None`**.)

## 4. Số node đi qua và Big-O

Với danh sách có `n` khách và vị trí người dùng nhập là `k` (`1 <= k <= n`, riêng chèn `1 <= k <= n + 1`):

| Phương thức | Số node đi qua (vị trí `k`) | Big-O |
|---|---|---|
| `get(k - 1)` | `k` node (dừng ở node thứ `k`) | `O(n)` (tốt nhất `O(1)` ở đầu, xấu nhất `O(n)` ở cuối) |
| `insert_at(k - 1, v)` | `k = 1`: `0` bước duyệt (`O(1)`); `k > 1`: đi qua `k - 1` node để tới `prev` | `O(n)` (tốt nhất `O(1)` khi chèn ở vị trí `1`, xấu nhất `O(n)` ở gần cuối/cuối) |
| `remove_at(k - 1)` | `k = 1`: `0` bước duyệt (`O(1)`); `k > 1`: đi qua `k - 1` node để tới `prev` | `O(n)` (tốt nhất `O(1)` khi xóa vị trí `1`, xấu nhất `O(n)` khi xóa `tail` vì không có con trỏ `prev`) |
| `page(customers, k)` | Duyệt `k` node tới đầu trang + tối đa `PAGE_SIZE = 3` node (cộng `count()` duyệt `n` node để kiểm tra biên) | `O(n)` |

## 5. So với list Python

Khi **chèn ở vị trí `1` (đầu danh sách)** trên danh sách có `n` khách:
- **Danh sách liên kết đơn (`PreorderList`):** Chỉ tạo 1 node mới, nối `new_node.next = self.head` và cập nhật `self.head = new_node` -> **không dịch phần tử nào**, tốn **`O(1)`** thời gian.
- **`list` Python (mảng động):** Phải **dịch toàn bộ `n` tham chiếu** sang phải 1 ô (và đôi khi cấp phát mảng mới gấp đôi rồi chép lại cả `n` phần tử) -> tốn **`O(n)`** thời gian.

Ngược lại, khi đọc trực tiếp theo chỉ số `get(k)` thì `list` Python tốn **`O(1)`**, còn danh sách liên kết đơn phải duyệt tuần tự `O(k)` (`O(n)` xấu nhất).
