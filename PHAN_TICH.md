# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Chu Đình Minh
- **Lớp:** CNTT3
- **Link repository:** https://github.com/061019-top/CNTT3_IT301_MiniProject01
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Intel64 Family 6 Model 158 Stepping 10 (GenuineIntel), Windows 11 (10.0.26300), Python 3.14.5

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | `LinkedQueue` (danh sách liên kết đơn có `head`, `tail`, `_size`) | `enqueue` $O(1)$, `dequeue` $O(1)$, `size` $O(1)$ | Phục vụ đúng thứ tự vào trước ra trước (FIFO), thêm cuối và lấy đầu đều $O(1)$ chặt chẽ, đáp ứng ràng buộc C-02 | `list` Python với `pop(0)` bị loại vì lấy phần tử đầu phải dịch toàn bộ $n - 1$ phần tử còn lại mất $O(n)$ |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` riêng (`hang_uu_tien`, `hang_thuong`) + biến đếm `_lien_tiep` | `goi_xe` $O(1)$, `so_xe_cho` $O(1)$ | Tách 2 hàng FIFO kết hợp bộ đếm liên tiếp giúp gọi luân phiên `3 ưu tiên : 1 thường` trong $O(1)$ mà không bỏ quên xe thường | Một hàng đơn phải duyệt chèn/tìm theo mức pin (tốn $O(n)$ mỗi lần xếp hoặc gọi xe) |
| Xe rời hàng chờ (FR-07) | `LinkedQueue.roi_hang(value)` duyệt bằng 2 con trỏ `prev`, `target` | `roi_hang` $O(n)$ thời gian, $O(1)$ bộ nhớ phụ | Tháo đúng node đầu tiên khớp biển số và cập nhật `head`, `tail`, `_size` trực tiếp mà không cấp phát hàng đợi mới | Đổ toàn bộ sang hàng đợi tạm để lọc rồi chép lại sẽ tốn thêm $O(n)$ bộ nhớ phụ |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` (`ds_lich`) + hai `LinkedStack` (`_lich_su`, `_lam_lai`) | `push`, `pop`, `clear` $O(1)$; lưu vết vị trí khi huỷ | Ngăn xếp LIFO khớp tự nhiên với cơ chế Hoàn tác thao tác gần nhất và Làm lại; `clear()` $O(1)$ khi có thao tác mới | Lưu toàn bộ bản sao `ds_lich` ở mỗi bước vào lịch sử sẽ tốn $O(n)$ bộ nhớ cho mỗi lần thao tác |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | `append` $O(1)$, tự loại phần tử cũ nhất khi đầy | `deque(maxlen=5)` tự động giữ đúng 5 phần tử gần nhất theo thứ tự cũ trước mới sau với chi phí $O(1)$ | `list` + `pop(0)` mỗi khi vượt 5 phần tử tốn công quản lý thủ công và dịch mảng |
| Tính tiền theo bậc (FR-08) | Đệ quy tuyến tính trên `list` bậc giá `BANG_GIA` | `tien_sac` $O(b)$ ($b$ là số bậc giá) | Mỗi bước xử lý phần kWh nằm trong bậc đầu và gọi đệ quy cho phần kWh vượt bậc trên `bang_gia[1:]`, không cần vòng lặp | Dùng hàm bậc cao (`sum`, `map`) hoặc vòng lặp vi phạm quy định FR-08 |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| `LinkedQueue.enqueue` | $O(1)$ | Tạo một `Node` mới và gắn trực tiếp sau `tail` (hoặc gán `head = tail` khi rỗng) mà không duyệt danh sách. |
| `LinkedQueue.dequeue` | $O(1)$ | Đọc giá trị tại `head`, dời `head = head.next` (cập nhật `tail = None` nếu rỗng) và giảm `_size` trong thời gian hằng số. |
| `LinkedQueue.roi_hang` | $O(n)$ | Trong trường hợp xấu nhất (xe nằm ở cuối hoặc không có trong hàng), vòng lặp phải duyệt qua cả $n$ node từ `head`. |
| `LichSac.huy_lich` | $O(n)$ | Phải duyệt tìm `bien_so` trong `ds_lich` và dùng `ds_lich.pop(vi_tri)` dịch các phần tử phía sau sang trái. |
| `LichSac.hoan_tac` (thao tác huỷ) | $O(n)$ | Phục hồi phần tử đã huỷ bằng `ds_lich.insert(vi_tri, bien_so)` phải dịch các phần tử từ `vi_tri` sang phải tối đa $n$ vị trí. |
| `TramSac.xe_den` | $O(n)$ | Do ràng buộc C-03 không dùng `set`/`dict`, phải duyệt qua các node của cả hai hàng chờ để kiểm tra trùng biển số. |
| `TramSac.goi_xe` | $O(1)$ | Chỉ kiểm tra điều kiện rỗng/`_lien_tiep`, gọi `dequeue()` ở một trong hai hàng và `append` vào `gan_day` đều mất $O(1)$. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 61.8 | 8.5 | 1.5
40000 | 204.5 | 18.5 | 2.8
80000 | 1066.1 | 33.0 | 10.3
```

Nhận xét: Khi `n` tăng gấp đôi (`20.000 -> 40.000 -> 80.000`), thời gian của `list.pop(0)` tăng vọt khoảng **3,3 lần đến 5,2 lần** (tiệm cận quy luật bậc hai $O(n^2)$) vì mỗi lần lấy phần tử đầu đều phải dồn toàn bộ các phần tử còn lại sang trái. Ngược lại, `LinkedQueue` tăng gần tuyến tính khoảng **1,8 đến 2,2 lần** (độ phức tạp $O(n)$ cho $n$ lần `dequeue()` $O(1)$) và `deque` luôn nhanh nhất (chỉ `10,3 ms` cho `80.000` phần tử nhờ cài đặt bằng khối bộ nhớ liên kết ở tầng C). Do đó, VoltGo nên dùng `LinkedQueue` (hoặc `deque` ở môi trường thực tế) để đảm bảo thao tác gọi xe luôn nhanh $O(1)$, không bị nghẽn khi lượng xe tăng cao.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| `ai_tong_kwh` | **Đúng** | $O(n)$ | Cộng dồn trường `"kwh"` qua từng phần tử, trả `0` khi danh sách rỗng và không làm thay đổi đầu vào `ds_phien`. |
| `ai_bo_phien_xong` | **Sai** | $O(n^2)$ | Gọi `ds_phien.remove(phien)` ngay trong vòng lặp `for` nên vừa làm thay đổi list gốc `ds_phien` (vi phạm yêu cầu), vừa bỏ sót các phiên `"xong"` đứng liền nhau và tốn $O(n^2)$ thời gian. |
| `ai_dem_luot` | **Đúng logic, chậm hiệu năng** | $O(n^2)$ | Trả về đúng `(bien_so, so_luot)` theo thứ tự xuất hiện đầu tiên nhưng kiểm tra `[cap[0] for cap in ket_qua]` và gọi `ds_bien_so.count(bs)` bên trong vòng lặp khiến tổng chi phí thành $O(n^2)$. |
