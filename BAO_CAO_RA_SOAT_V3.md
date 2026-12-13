# Báo cáo rà soát và hoàn thiện – Website V3

**Ngày:** 13/12/2026  
**Phạm vi:** Trang chủ, toàn bộ 7 chương và sổ tay ML, cùng giao diện và bộ công cụ dựng trang.

## 1. Hai yêu cầu chính đã xử lý

### 1.1. Loại bỏ bố cục kiểu frame

- Bản V2 có sidebar cố định 250 px ở các màn hình desktop rộng; V3 bỏ hẳn việc dành không gian cố định cho sidebar.
- Từ điện thoại 320 px đến desktop 1280 px, bài đọc sử dụng một vùng nội dung chính căn giữa. Menu chương ở dạng **drawer (hộp điều hướng nổi)**: mặc định nằm ngoài màn hình, chỉ xuất hiện khi bấm `☰`.
- Khi đóng menu, nó có `aria-hidden=true` và `inert` để tránh được bàn phím điều hướng tới các liên kết không nhìn thấy.
- Tìm kiếm mở bằng biểu tượng kính lúp. Không có ô tìm kiếm chiếm thêm một vùng cao trên mỗi chương; kích cỡ chữ có thể tăng/giảm.
- Bảng rộng cuộn độc lập; các thẻ kể chuyện xếp **một cột** trên điện thoại, hai cột ở màn hình lớn.
- Mục lục chi tiết theo mục được thu gọn và hiển thị sau tên chương, không nằm trên đầu trước tiêu đề.

### 1.2. Tăng khả năng nhớ lâu các chỉ số ML

| Chủ đề | Ví dụ được thêm vào V3 | Trọng tâm ghi nhớ |
|---|---|---|
| **Confusion Matrix** | Camera báo mất bánh trong tủ lạnh; SVG bốn ô và 4 thẻ giải thích | TP báo đúng, FP báo oan, FN bỏ sót, TN bình yên; luôn định nghĩa lớp dương |
| **Accuracy** | 1.000 đơn hàng, chỉ 10 gian lận; dự báo tất cả hợp lệ đạt 99% Accuracy | Accuracy cao vẫn có thể không phát hiện được sự cố hiếm |
| **Precision** | Hệ thống chỉ đưa một cảnh báo đúng trên 30 ca cần kiểm tra | 100% Precision vẫn có thể chỉ đạt Recall ~3,3% |
| **Recall** | Hệ thống báo tất cả 100 ca, 30 ca thực sự cần kiểm tra; chuyện chuông báo cháy | Recall 100% vẫn có thể sinh 70 cảnh báo sai |
| **F1** | Hai bộ cảnh báo cùng 140 phiên; F1 giống nhau ~61,5%, FP/FN rất khác | F1 không tự nói hậu quả nghiệp vụ |
| **Specificity/FPR** | 10.000 lượt vào cửa hợp lệ, FPR 1% tạo ~100 lượt chặn nhầm | Tỷ lệ nhỏ vẫn có thể là nhiều trường hợp |
| **FPR/FDR** | 1.000 giao dịch, gian lận hiếm: TP9, FP50, FN1, TN940 | FPR 5,05% nhưng FDR 84,75%; mẫu số khác |
| **MAE** | Dự báo giao hàng và sai số có dấu; chuyện “sắp đến” | MAE đo độ lớn trung bình, không đo hướng sai |
| **RMSE** | Hai hệ thống cùng MAE=4°C nhưng RMSE=4°C và 8°C | RMSE nhạy hơn với sai số lớn |
| **MAPE** | Bán 1, 1.000 hoặc 0 cốc cà phê, cùng sai 10 cốc | Sai số % có thể cực lớn hoặc không xác định |

Các chương 1–7 cũng được tăng ví dụ tình huống gắn nghề nghiệp: báo động máy chủ, điểm bất thường, Brier trên API, cảnh báo kho lạnh, dự báo tài nguyên, quyết định phát hành. Các kiến thức nâng cao trước đó được giữ lại.

**Giới hạn diễn giải:** Truyện vui là ví dụ giả định, không mô tả người thật, hành vi thật hoặc kiểm định y khoa/ngân hàng. Hình mới không sao chép hình minh họa do giảng viên gửi.

## 2. Kiểm tra công thức và kết quả

- 9 trang nội dung HTML: trang chủ, 7 chương, sổ tay ML.
- 142/142 công thức TeX được xuất thành tệp SVG hợp lệ về cấu trúc XML, không có công thức MathJax lỗi trong quá trình build.
- 8 hình SVG minh họa (7 biểu đồ/bảng từ V2 và 1 hình bốn ô mới).
- Đối chiếu phép tính độc lập: hai mô hình F1 giống nhau theo mẫu số, Precision/Recall cực trị, FPR và FDR của giao dịch hiếm, RMSE từ sai số 16°C, các ví dụ đã có ở V2.
- Không có liên kết nội bộ đến mục không tồn tại; ảnh tham chiếu được lưu trong bộ website; không sử dụng phụ thuộc CDN khi học viên đọc.

## 3. Kiểm thử trình duyệt

Kiểm tra tự động với Chromium tại độ rộng 320, 360, 390, 768, 1280 px trên trang chủ, Chương 4, Chương 5, Chương 6, Chương 7 và Sổ tay ML:

- Không tràn ngang toàn trang trong các trường hợp kiểm tra.
- Thanh menu đóng mặc định ở cả mobile/desktop, không chiếm vùng đọc cố định.
- Nút mở/đóng mục lục, tìm tên chỉ số FPR, bấm Escape để đóng tìm kiếm hoạt động.
- Hình và công thức của trang đang đọc đều tải được trong bản xem trước HTML tự chứa.
- Có bản `SoTay_Internet_ML_V3_XemTruoc_Offline.html` đọc trực tiếp mà không cần đăng lên GitHub trước.

## 4. Những việc không tuyên bố đã hoàn thành

- Chưa triển khai web lên một repository của người dùng.
- Chưa kiểm thử thiết bị iPhone/Safari hoặc khảo sát sinh viên thật.
- Không tuyên bố các ví dụ giả định là kết quả đo trên tổ chức, cơ sở y tế hoặc hệ thống ngoài đời.

**Đề xuất nghiệm thu thực tế:** mở bản V3 trên điện thoại thật, thử đọc liên tục vài phút các mục Confusion Matrix, Precision, F1 và MAPE; sau khi xuất bản GitHub Pages, kiểm tra một vòng các đường dẫn có dấu `#`.
