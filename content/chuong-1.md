# Chương 1. Kiến trúc và công nghệ ứng dụng Internet

## 1. Một dịch vụ Internet thực hiện những gì?

Khi mở ứng dụng tra cứu, máy khách (**Client**) gửi yêu cầu (**Request**). Máy chủ (**Server**) nhận yêu cầu, thực hiện xử lý hoặc truy vấn dữ liệu, rồi trả **Response**. Giao thức **HTTP** quy định cách trao đổi yêu cầu/phản hồi; **JSON** là một dạng thể hiện dữ liệu phổ biến.

Một yêu cầu thành công về mặt kỹ thuật chưa chắc làm người dùng hài lòng. Màn hình báo “thành công” sau 12 giây vẫn có thể là một trải nghiệm tồi. Vì vậy cần nhìn **kết quả đúng**, **thời gian đáp ứng**, **tình trạng lỗi** và **khả năng duy trì dịch vụ** cùng lúc.

| Thành phần | Vai trò | Ví dụ |
|---|---|---|
| Client | Gửi yêu cầu, hiển thị kết quả | Trình duyệt hoặc ứng dụng điện thoại |
| Server | Xử lý yêu cầu | API dự báo độ trễ |
| HTTP status | Báo tình trạng xử lý | `200`, `400`, `404`, `500` |
| JSON | Chứa dữ liệu trao đổi | `{"latency_ms": 75}` |
| Log/metric | Giúp theo dõi vận hành | 120 yêu cầu/giây, P95 180 ms |

## 2. Độ trễ: trung bình chưa phải toàn bộ sự thật

Nếu 19 lượt truy cập mất 50 ms và lượt thứ 20 mất 800 ms, độ trễ trung bình là:

$$\overline T=\frac{19\times50+800}{20}=87.5\ \mathrm{ms}$$

Theo quy ước **nearest rank** (xếp tăng dần và chọn hạng làm tròn lên), $P95=50$ ms, trong khi $P99=800$ ms. Điều này không có nghĩa lượt truy cập 800 ms không quan trọng. P95 và P99 nhấn mạnh những phần khác nhau của phân phối.

> **Nhớ nhanh:** Mean trả lời “trung bình bao lâu”; P95 hỏi “ít nhất 95% lượt có thời gian không vượt quá mức nào?”. Cần ghi rõ quy ước tính phân vị và không được tùy tiện loại yêu cầu timeout khỏi đánh giá chất lượng.

## 3. Dữ liệu cho học máy bắt đầu từ nhật ký hoạt động

Giả sử mỗi phút hệ thống ghi lại `requests_per_second`, `cpu_percent`, `queue_length` và `latency_ms`.

- **Feature (đặc trưng):** thông tin dùng để dự báo, ví dụ CPU và hàng đợi.
- **Label/Target (nhãn/mục tiêu):** điều cần dự báo, ví dụ “sắp quá tải” (0/1) hoặc độ trễ (ms).
- **Model:** quy tắc đã học từ dữ liệu để áp dụng cho trường hợp mới.
- **Prediction:** dự đoán của mô hình; chưa phải sự thật được kiểm chứng.

Phát hiện bất thường (anomaly detection) hữu ích khi khó thu thập đầy đủ nhãn các sự cố. Một **luật ngưỡng** có thể cảnh báo khi CPU vượt 90%; **Isolation Forest** tìm các điểm có mẫu hình khác biệt so với dữ liệu thường gặp. Khác biệt không đồng nghĩa chắc chắn bị tấn công hoặc xảy ra lỗi.

## 4. Ví dụ ML: luật ngưỡng và Isolation Forest

Trong ví dụ mô phỏng của notebook Chương 1, trên **200 mẫu kiểm thử**:

| Phương pháp | TN | FP | FN | TP |
|---|---:|---:|---:|---:|
| Luật ngưỡng | 154 | 6 | 15 | 25 |
| Isolation Forest | 154 | 6 | 13 | 27 |

Cả hai có 6 cảnh báo nhầm. Isolation Forest phát hiện thêm 2 trường hợp bất thường nhưng bỏ sót ít hơn. Đừng dừng lại ở câu “mô hình tốt hơn”: cần tính Recall, Precision, F1 và xem chi phí thực tế của cảnh báo nhầm/bỏ sót.

Với Isolation Forest:

$$\mathrm{Precision}=\frac{27}{27+6}\approx81.8\%$$

$$\mathrm{Recall}=\frac{27}{27+13}=67.5\%$$

**Ví dụ đời sống:** Một ứng dụng phát hiện máy điều hòa “có biểu hiện lạ”. Cảnh báo nhầm làm kỹ thuật viên mất công kiểm tra (**FP**), bỏ sót sự cố làm phòng nóng lên (**FN**). Tỷ lệ nào quan trọng hơn phụ thuộc hậu quả của từng loại lỗi.

## 5. Một phút đọc kết quả: tốt hơn ở chỗ nào?

Cùng **200 mẫu Test**, cả hai phương pháp có 40 bất thường thật và 160 trường hợp bình thường. Ta tính tiếp từ bốn ô của bảng trên:

| Cách đánh giá | Luật ngưỡng | Isolation Forest |
|---|---:|---:|
| Precision — cảnh báo đưa ra có đúng không? | $25/31\approx80.6\%$ | $27/33\approx81.8\%$ |
| Recall — bất thường thật có phát hiện được không? | $25/40=62.5\%$ | $27/40=67.5\%$ |
| F1 — kết hợp Precision và Recall | $50/71\approx70.4\%$ | $54/73\approx74.0\%$ |

**Vì sao dùng?** Một hệ thống cảnh báo phải quan tâm cả báo nhầm (FP) lẫn bỏ sót (FN). **Kết quả nói gì?** Isolation Forest tốt hơn một ít trên bộ mô phỏng này, không phải tốt hơn mọi nơi. **Khi không nên dùng?** Nếu chưa có nhãn bất thường thật, không thể tính Precision/Recall/F1 một cách đáng tin chỉ từ điểm bất thường mà mô hình tự sinh.

**Tình huống vui:** Một nhân viên thường vào hệ thống lúc 9 giờ nhưng hôm nay vào lúc 5 giờ sáng. Việc đăng nhập “khác thói quen” có thể đáng kiểm tra, **không** đủ để kết luận tài khoản bị chiếm đoạt. Phân biệt *bất thường* và *nguy hiểm* là bài học quan trọng của phát hiện bất thường.

## Chuyện dễ nhớ: “khác thường” chưa phải “có tội”

Một cổng Internet ghi nhận tài khoản đăng nhập lúc 02:00, rất khác giờ làm việc thông thường. Isolation Forest có thể đánh dấu là **bất thường**, nhưng người dùng biết đâu đang hoàn thành bài tập sau ca trực. Điểm bất thường chưa phải bằng chứng tấn công, và **không phải xác suất có tội**.

Nếu đã có nhãn xác minh, ta mới đo được TP, FP, FN, TN: cảnh báo nhầm làm phiền người dùng; bỏ sót khiến người vận hành không biết trường hợp cần xem. Hãy nhớ *“lạ” là tín hiệu kiểm tra, không phải kết luận.*

## Ghi nhớ Chương 1

**Client–Server** tạo nên đường đi của một yêu cầu; **Mean/P95/P99** diễn tả chất lượng thời gian; **Feature/Label** là ngôn ngữ đầu tiên của ML. Muốn đánh giá một hệ thống cảnh báo, hãy xác định rõ lớp dương trước rồi đọc **TP, TN, FP, FN**. Các kết quả nêu trên là mô phỏng trong notebook, không phải phép đo dịch vụ triển khai thật.
