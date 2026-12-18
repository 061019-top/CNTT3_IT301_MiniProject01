# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Antigravity (Gemini 4 Hydrogen) | Phiên làm việc nội bộ cục bộ (không có link web công khai) | Hỗ trợ triển khai Nhóm B (`tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`), kiểm tra và phản biện mã `ai_thong_ke.py` |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| `ai_tong_kwh` | **giữ** | `[] -> 0`; `[{"kwh": 10}, {"kwh": 20}] -> 30` | Duyệt một lượt cộng dồn đúng với mọi trường hợp (rỗng, 1 phiên, nhiều phiên), độ phức tạp $O(n)$, không sửa `ds_phien`. |
| `ai_bo_phien_xong` | **loại bỏ** *(viết lại bằng `bo_phien_xong`)* | `ds = [{"bien_so":"A","kwh":10,"trang_thai":"xong"}, {"bien_so":"B","kwh":20,"trang_thai":"xong"}, {"bien_so":"C","kwh":15,"trang_thai":"dang_sac"}]` $\to$ `ai_bo_phien_xong(ds)` trả sai `[{'bien_so': 'B', ..., 'trang_thai': 'xong'}, {'bien_so': 'C', ...}]` và sửa `len(ds)` thành `2`; `bo_phien_xong(ds)` trả đúng `[{'bien_so': 'C', ...}]` và giữ `len(ds) == 3` | Mã AI vừa sửa trực tiếp `ds_phien` tại chỗ (sai yêu cầu không sửa đầu vào), vừa nhảy qua phần tử `"xong"` liền kề khi dùng `remove` trong `for` và chạy $O(n^2)$; viết lại `bo_phien_xong` tạo list mới trong $O(n)$. |
| `ai_dem_luot` | **giữ** *(đúng kết quả, lưu ý nhược điểm $O(n^2)$)* | `['51K-111.11', '30A-222.22', '51K-111.11']` $\to$ `[('51K-111.11', 2), ('30A-222.22', 1)]`; `[] -> []` | Cho kết quả đúng về mặt nghiệp vụ theo thứ tự xuất hiện đầu tiên và không sửa đầu vào; chưa cần sửa theo đề (chỉ đánh giá), nhưng đã ghi rõ nhược điểm $O(n^2)$ trong `PHAN_TICH.md` (có thể tối ưu xuống $O(n)$ bằng `dict` nếu bỏ ràng buộc C-03). |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

- **Đoạn mã / vấn đề được kiểm chứng:**
  1. Trong `ai_thong_ke.py`, hàm `ai_bo_phien_xong` gọi `ds_phien.remove(phien)` bên trong vòng lặp `for phien in ds_phien:`. Khi thử bằng bộ dữ liệu biên có **hai phiên `"xong"` đứng liền nhau** (`A` ở chỉ số `0`, `B` ở chỉ số `1`), sau khi xoá `A`, `B` trượt xuống chỉ số `0` còn vòng lặp nhảy sang chỉ số `1` nên **bỏ sót phiên `B`**, đồng thời làm biến gốc `ds_phien` bị mất phần tử từ `3` xuống `2`. Đã loại bỏ cách làm này và viết `bo_phien_xong` trả về list mới trong $O(n)$.
  2. Ngoài ra, khi kiểm tra kịch bản biên cho `TramSac.goi_xe()` và `LichSac`, đã chạy thử các ca biên: gọi xe khi đã tích luỹ `3` xe ưu tiên trước lúc xe thường tới (xe thường được gọi ngay ở lượt kế tiếp), `tien_sac(0) == 0` và bảng giá 1 bậc, và kịch bản menu dài với đầu vào sai (`pin = "101"`, `"bad"`, `kwh = "0"`, `"201"`, `"abc"`, đặt/huỷ lịch trùng hoặc không tồn tại) để bảo đảm không phát sinh `Traceback`.
