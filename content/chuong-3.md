# Chương 3. Phát triển ứng dụng Internet và hệ thống phân tán

## 1. Một API đáng tin cần nhiều hơn một đường dẫn

API là hợp đồng giữa Client và Server: phương thức, đường dẫn, cấu trúc dữ liệu, mã phản hồi và quy tắc xử lý lỗi. **REST API** thường trao đổi JSON; **WebSocket** hỗ trợ trao đổi hai chiều qua một kết nối duy trì.

Khi nhiều người cùng sửa một đối tượng, **ETag/If-Match** có thể giúp tránh ghi đè phiên bản mới bằng dữ liệu cũ. Khi một sự kiện bị gửi lại, xử lý **idempotent** bảo đảm tác động nghiệp vụ không bị cộng hai lần.

Ví dụ một ngân hàng nhận lại cùng thông báo “đã thanh toán” vì mạng chập chờn. Hai bản tin không được biến thành hai lần trừ tiền. Đó là vấn đề **nhất quán và thiết kế xử lý sự kiện**, không phải chỉ vấn đề tốc độ mạng.

## 2. Worker, hàng đợi và P95

Một Server có nhiều worker xử lý yêu cầu đồng thời. Nếu yêu cầu đến nhanh hơn năng lực phục vụ trong thời gian kéo dài, hàng đợi tăng và thời gian phản hồi dài ra.

| Tình huống | Hiện tượng | Chỉ số cần xem |
|---|---|---|
| Ít yêu cầu | Hàng đợi ngắn | Mean, P95 |
| Giờ cao điểm | Hàng đợi dài | P95, P99, timeout |
| Thêm worker | Có thể giảm thời gian chờ | Throughput, P95, chi phí |

Thêm worker không luôn làm dịch vụ nhanh hơn: có thể gặp cổ chai ở database, mạng hoặc tài nguyên CPU. Cần đo trước và sau trên cùng điều kiện tải.

## 3. Khi mô hình ML trở thành một dịch vụ

Một chương trình học máy khi chạy độc lập trả một con số. Muốn dùng trong ứng dụng Internet, ta cần chuyển nó thành một API có đầu vào hợp lệ, quản lý phiên bản mô hình, kết quả dự báo và cơ chế ghi nhận lỗi.

**Logistic Regression** là mô hình phân loại thường trả xác suất ước lượng cho lớp dương. Hàm sigmoid có dạng:

$$\sigma(z)=\frac{1}{1+e^{-z}}$$

Nếu $\sigma(z)=0.82$, có thể diễn giải là điểm xác suất mô hình ước lượng cho lớp 1 bằng 0,82 (với điều kiện mô hình và cách diễn giải phù hợp); **không** có nghĩa sự cố chắc chắn xảy ra 82% trong mọi hoàn cảnh hoặc mô hình đã được hiệu chuẩn tốt.

Để biến xác suất thành cảnh báo, ta chọn một **ngưỡng**: ví dụ $p\geq0.5$ thì dự báo lớp 1. Ngưỡng thấp thường làm Recall tăng nhưng có thể tăng FP. Chọn ngưỡng bằng Validation, không điều chỉnh theo kết quả cuối cùng trên Test.

## 4. Vì sao cần đánh giá cả xác suất?

Hai mô hình có thể dự báo nhãn 0/1 giống nhau nhưng đưa ra xác suất rất khác nhau. Nếu một sự cố thực sự xảy ra, dự báo 0,51 và 0,99 đều được phân lớp 1 ở ngưỡng 0,5, song chất lượng dự báo xác suất có thể khác.

**Brier Score** đánh giá sai số bình phương giữa xác suất dự báo và nhãn thật (0 hoặc 1):

$$\mathrm{Brier}=\frac{1}{n}\sum_{i=1}^{n}(p_i-y_i)^2$$

Càng nhỏ càng tốt với cùng điều kiện đánh giá. **Log Loss** phạt mạnh những xác suất rất tự tin nhưng sai, nên cần giữ xác suất trong miền hợp lệ khi tính toán số học.

**Calibration (hiệu chuẩn):** Trong những trường hợp mô hình báo khoảng 70% nguy cơ, tỷ lệ xảy ra thực tế có xấp xỉ 70% không? Điều này khác với việc mô hình có xếp hạng trường hợp nguy cơ cao trước nguy cơ thấp tốt hay không.

## 5. Data Drift: dữ liệu thay đổi chưa chắc mô hình hỏng

Sau khi đưa mô hình vào API, lưu lượng có thể thay đổi vì lịch làm việc, mùa vụ, thiết bị mới hoặc hoạt động người dùng.

- **Data drift:** phân bố dữ liệu đầu vào đã thay đổi.
- **Concept drift:** quan hệ giữa đầu vào và kết quả mục tiêu đã thay đổi.
- **Model performance drift:** chất lượng dự báo đo bằng nhãn thực tế suy giảm; nguyên nhân cần được kiểm tra.

Drift là **tín hiệu cần kiểm tra**, không phải bằng chứng hệ thống đang bị tấn công. Cần kiểm tra chất lượng dữ liệu, độ trễ nhãn, sai số và khả năng phục hồi.

**Ví dụ vui:** Một hệ thống phân loại “thích đi làm sớm” từ giờ check-in có thể thấy dữ liệu đổi hẳn sau khi công ty chuyển sang làm việc linh hoạt. Không nên kết luận mọi người bỗng trở nên lười hơn — có thể quy tắc làm việc đã thay đổi.

## 6. Hai mô hình có F1 như nhau, nhưng xác suất khác nhau

Giả sử **có sự cố = 1** và ngưỡng dự báo là $0.5$. Bốn yêu cầu kiểm thử cho kết quả sau:

| Nhãn thật | Xác suất mô hình A | Xác suất mô hình B | Nhãn A và B ở ngưỡng 0,5 |
|---:|---:|---:|---|
| 1 | 0,90 | 0,70 | 1 |
| 0 | 0,80 | 0,51 | 1 |
| 1 | 0,60 | 0,80 | 1 |
| 0 | 0,10 | 0,10 | 0 |

Cả hai cùng có **TP = 2, FP = 1, FN = 0, TN = 1**, nên Precision $=2/3$, Recall $=1$, F1 $=0.8$. Nhưng khi đánh giá xác suất:

$$\mathrm{Brier}_A=\frac{0.1^2+0.8^2+0.4^2+0.1^2}{4}=0.205$$

$$\mathrm{Brier}_B=\frac{0.3^2+0.51^2+0.2^2+0.1^2}{4}\approx0.1000$$

**Vì sao dùng hai nhóm metric?** F1 chỉ thấy nhãn 0/1 sau ngưỡng; Brier còn xét độ lớn xác suất. **Kết quả nói gì?** B có Brier thấp hơn trên bốn ví dụ này, dù F1 bằng A. **Khi không nên dùng riêng Brier?** Khi quyết định cảnh báo có hậu quả lớn và cần biết cụ thể FP/FN ở ngưỡng vận hành; Brier thấp không chứng minh Recall đạt yêu cầu.

**Tình huống đời thường:** Hai người cùng nói “tôi chắc sẽ đến buổi họp” nhưng một người nói chắc 51%, người kia nói chắc 99%. Nếu cuối cùng họ vắng mặt, mức tự tin sai khác nhau; một phép đếm “đoán có/không” không thấy hết khác biệt đó. Đây là ví dụ về **dự báo xác suất**, không phải cách xác định động cơ của con người.

## Chuyện đời thường: cùng trả lời “đúng”, nhưng mức tự tin khác nhau

Hai ứng dụng trả lời “có khả năng kẹt xe” sau ngưỡng 0,5. Cả hai gắn nhãn giống nhau trên một tập đo nên Confusion Matrix, Accuracy và F1 giống nhau. Nhưng một ứng dụng nói xác suất **0,51** cho mọi ca, ứng dụng kia nói **0,95** trong ca rõ ràng và **0,55** trong ca khó. Việc đánh giá xác suất (Brier, Log Loss, Calibration) cho biết thêm thông tin mà chỉ số sau ngưỡng không thể phản ánh.

**Không suy từ 0,95 rằng 95% chắc chắn kẹt xe cho riêng một trường hợp:** cần kiểm tra độ tin cậy xác suất trên nhiều mẫu, nhiều mức dự báo và điều kiện dữ liệu phù hợp.

## Ghi nhớ Chương 3

**API đúng** cần hợp đồng dữ liệu và kiểm soát quyền; **sự kiện trùng** cần idempotency; **ML service** cần vừa đánh giá nhãn bằng Precision/Recall/F1, vừa đánh giá xác suất bằng Brier/Log Loss khi phù hợp. Triển khai không kết thúc ở `.predict()`.
