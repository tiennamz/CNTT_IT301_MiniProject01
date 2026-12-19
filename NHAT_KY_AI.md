# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Antigravity AI | (Chèn link chia sẻ nếu có) | Hoàn thiện Phần 2 (tram_sac.py, tien_sac.py, do_hieu_nang.py, main.py, sửa ai_thong_ke.py) và kiểm thử |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | [{"kwh": 10}, {"kwh": 25}] → 35; [] → 0 | Đúng yêu cầu, chạy O(n), không làm biến đổi đầu vào |
| ai_bo_phien_xong | Sửa (viết bo_phien_xong) | ds = [{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 15, "trang_thai": "xong"}] → ai_bo_phien_xong(ds) trả về [{"bien_so": "51K-222.22", ...}] (bỏ sót phần tử thứ 2) và làm thay đổi ds | Xoá phần tử trong khi duyệt for gây lệch chỉ số; dùng list comprehension tạo list mới giúp đạt O(n) và giữ nguyên ds_phien |
| ai_dem_luot | Sửa (nếu tối ưu hiệu năng) / Giữ tạm cho dữ liệu nhỏ | ["51K-111.11", "30A-222.22", "51K-111.11"] → [("51K-111.11", 2), ("30A-222.22", 1)] | Kết quả đúng theo thứ tự xuất hiện đầu tiên nhưng độ phức tạp O(n²) do tạo list và gọi .count() trong vòng lặp |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

- **Trường hợp kiểm chứng biên ở TramSac.xe_den (Phần trăm pin):** Khi nhập chuỗi số thực hoặc boolean như "15.5" hoặc 15.5 hoặc True, nếu chỉ gọi int(pin_text) thì Python sẽ ép kiểu int(15.5) == 15 và int(True) == 1 mà không báo lỗi.
- **Dữ liệu thử làm lộ lỗi:** tram.xe_den("51K-123.45", 15.5) và tram.xe_den("51K-123.45", True) — đúng ra phải báo ValueError("Pin phải là số nguyên từ 0 đến 100").
- **Cách sửa:** Kiểm tra isinstance(pin_text, (bool, float)) trước khi gọi int(str(pin_text).strip()), đồng thời kiểm tra biên 0 <= pin <= 100 để đảm bảo cả "0" và "100" hợp lệ còn "-1", "101", "abc", "", 15.5 đều báo đúng lỗi.
- **Kiểm chứng giao diện menu (main.py):** Chạy kịch bản tự động qua subprocess với các lựa chọn sai (11, xyz), biển số sai (abc), pin âm (-5), xe trùng, huỷ lịch không tồn tại và tính tiền ngoài khoảng (0, 201, abc) để chắc chắn chương trình không bị dừng bởi ngoại lệ và in đúng định dạng từng chữ theo mục 3.2 của SRS.
