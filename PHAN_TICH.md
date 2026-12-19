# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** (Điền họ tên sinh viên)
- **Lớp:** (Điền lớp)
- **Link repository:** (Điền link GitHub [Tên Lớp]_IT301_MiniProject01)
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** AMD64 Family 23 Model 24 Stepping 1 (AuthenticAMD), Windows 11 (10.0.26300-SP0), Python 3.15.2

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | LinkedQueue (danh sách liên kết đơn có head, tail, _size) | enqueue O(1), dequeue O(1), size O(1) | Thêm cuối và lấy đầu đều O(1), không bị dịch chuyển phần tử như list.pop(0) O(n) | list dùng pop(0) bị O(n) do phải dời toàn bộ phần tử phía sau; dict/set không giữ thứ tự FIFO chuẩn theo yêu cầu tự cài |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai LinkedQueue (hang_uu_tien, hang_thuong) + biến đếm _lien_tiep | goi_xe O(1), so_xe_cho O(1) | Tách riêng hai hàng FIFO và dùng biến đếm số xe ưu tiên liên tiếp giúp quyết định gọi xe trong O(1) | Một hàng chung rồi quét tìm xe pin < 20% mất O(n) mỗi lần gọi xe; heapq không đảm bảo cơ chế luân phiên 3:1 |
| Xe rời hàng chờ (FR-07) | Duyệt tuần tự trên LinkedQueue.roi_hang | roi_hang O(n) | Có thể xoá node ở đầu, giữa, cuối bằng cách nối lại con trỏ next và cập nhật head/tail trong O(1) sau khi tìm thấy | dict/set không được dùng theo ràng buộc C-03 và không phù hợp thứ tự hàng chờ; mảng động phải dời phần tử |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | list (ds_lich) + hai LinkedStack (_lich_su, _lam_lai) | push/pop/peek/clear O(1); dat_lich/huy_lich O(n) | Ngăn xếp LIFO khớp tự nhiên với cơ chế Hoàn tác (undo) và Làm lại (redo) theo thao tác gần nhất | Lưu toàn bộ bản sao ds_lich vào stack tốn O(n) bộ nhớ mỗi thao tác thay vì O(1) như lưu tuple thao tác |
| Danh sách 5 xe vừa gọi (FR-06) | collections.deque(maxlen=5) | append O(1), duyệt in O(1) (tối đa 5 phần tử) | Tự động đẩy phần tử cũ nhất ra khi vượt quá 5 xe và giữ nguyên thứ tự cũ trước – mới sau | list phải pop(0) O(n) mỗi khi vượt 5 phần tử; LinkedQueue cần viết thêm logic giới hạn kích thước |
| Tính tiền theo bậc (FR-08) | Đệ quy trên danh sách bậc BANG_GIA (list tuple) | Độ sâu đệ quy O(k) với k là số bậc giá | Đáp ứng yêu cầu đệ quy không dùng vòng lặp, dễ mở rộng khi thay đổi số lượng hoặc mức bậc giá | Vòng lặp for/while bị cấm bởi ràng buộc FR-08; if/elif cứng không linh hoạt khi truyền bang_gia khác |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Chỉ tạo node mới và gắn trực tiếp vào con trỏ tail |
| LinkedQueue.dequeue | O(1) | Chỉ lấy giá trị tại head và dịch head sang head.next |
| LinkedQueue.roi_hang | O(n) | Trường hợp xấu nhất phải duyệt qua toàn bộ n node để tìm giá trị cần xoá |
| LichSac.huy_lich | O(n) | Cần tìm vị trí và dùng list.pop(vi_tri) nên phải dịch tối đa n phần tử |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Khi hoàn tác thao tác huỷ phải gọi ds_lich.insert(vi_tri, bien_so) làm dịch tối đa n phần tử |
| TramSac.xe_den | O(n) | Phải duyệt qua cả hai hàng chờ để kiểm tra biển số trùng trước khi xếp hàng |
| TramSac.goi_xe | O(1) | Chỉ kiểm tra rỗng, biến đếm và gọi dequeue() + deque.append() đều O(1) |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
|---|---|---|---|
| 20000 | 71.6 | 7.5 | 1.4 |
| 40000 | 1060.7 | 46.0 | 8.9 |
| 80000 | 1814.0 | 21.0 | 3.6 |

Nhận xét: Khi n tăng gấp đôi, thời gian của list.pop(0) tăng rất mạnh (khoảng 4 lần ở mức lý thuyết O(n²), thực tế từ 71.6 ms lên 1060.7 ms rồi 1814.0 ms) vì mỗi lần pop(0) phải dịch chuyển toàn bộ các phần tử còn lại trong mảng. Trong khi đó, LinkedQueue.dequeue() và deque.popleft() đều có độ phức tạp O(1) cho mỗi lần lấy, nên tổng thời gian lấy hết n phần tử chỉ tăng tuyến tính O(n) (nhanh hơn hàng trăm lần so với list.pop(0) ở n = 80000; dao động nhỏ ở n = 40000 do bộ thu gom rác/lập lịch CPU của hệ điều hành). deque nhanh hơn LinkedQueue vì được cài đặt bằng C trong thư viện chuẩn Python. Với VoltGo, nên dùng LinkedQueue (để rèn luyện cấu trúc dữ liệu theo yêu cầu phần 1) hoặc collections.deque trong thực tế, tuyệt đối tránh list.pop(0) cho hàng đợi lớn.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt qua từng phiên một lần và cộng dồn phien["kwh"], trả về đúng tổng kWh (trả 0 nếu rỗng) |
| ai_bo_phien_xong | Sai | O(n²) | Xoá phần tử trực tiếp bằng ds_phien.remove(phien) trong khi đang duyệt for làm bỏ sót phần tử "xong" đứng liền sau và làm thay đổi danh sách đầu vào ds_phien; mỗi lần remove tốn O(n) |
| ai_dem_luot | Đúng chức năng, kém hiệu năng | O(n²) | Giữ đúng thứ tự xuất hiện đầu tiên và đếm đúng số lượt, nhưng kiểm tra bs not in [cap[0] for cap in ket_qua] và gọi ds_bien_so.count(bs) bên trong vòng lặp làm độ phức tạp lên O(n²) |
