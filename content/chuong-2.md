# Chương 2. Lập trình giao tiếp mạng với Python

## 1. TCP và UDP khác nhau ở đâu?

**TCP** cung cấp luồng byte tin cậy, có thứ tự; ứng dụng phải tự định nghĩa ranh giới giữa các thông điệp. Cách đơn giản là thêm **tiền tố độ dài**, để bên nhận biết cần đọc bao nhiêu byte.

**UDP** truyền datagram, không bảo đảm gói đến, không trùng hay đúng thứ tự. Hệ thống cảm biến có thể gắn `sequence_number` để phát hiện bản ghi đến thiếu hoặc trùng. Việc có phát hiện được mọi mất gói hay không còn phụ thuộc phạm vi và trạng thái theo dõi.

| Tình huống | Cách tiếp cận |
|---|---|
| Gửi bản tin cần giữ đúng thứ tự | TCP + framing ở tầng ứng dụng |
| Thu nhận telemetry nhỏ, nhanh | UDP khi phù hợp, kèm số thứ tự và kiểm tra |
| Gửi lại vì chưa nhận ACK | Cần nhận diện sự kiện trùng |
| Nhiều yêu cầu đồng thời | Điều phối bất đồng bộ hoặc nhiều worker |

## 2. Concurrency không đồng nghĩa Parallelism

**Concurrency** là tổ chức nhiều công việc cùng tiến triển; **Parallelism** là thực thi nhiều công việc thực sự cùng lúc trên các tài nguyên xử lý. Với các yêu cầu chủ yếu chờ I/O, `asyncio` có thể giúp một chương trình phục vụ nhiều kết nối hiệu quả hơn mà không nhất thiết làm mọi tác vụ tính toán nhanh hơn.

**Throughput** đo số công việc hoàn thành mỗi giây; **latency** đo thời gian một công việc hoàn thành. Chúng liên quan nhưng không phải phép nghịch đảo đơn giản của nhau trong mọi hệ thống có hàng đợi và xử lý đồng thời.

## 3. Từ chỉ số CPU đến dự báo quá tải bằng Decision Tree

Hệ thống mạng có thể dự báo nguy cơ quá tải từ các đặc trưng như CPU, số kết nối và độ dài hàng đợi. **Decision Tree (cây quyết định)** chia dữ liệu bằng các câu hỏi điều kiện; kết quả cuối của một nhánh là dự đoán.

Ví dụ mô phỏng: “CPU trên 80% và hàng đợi trên 30?” có thể là một nhánh của cây. Tuy nhiên, cây huấn luyện bằng dữ liệu có thể phát hiện những kết hợp khác; không được xem ví dụ đó là quy luật luôn đúng.

Một **baseline** cần được đưa vào so sánh: chẳng hạn luật “CPU trên 85% thì cảnh báo”. Cả baseline và Decision Tree phải được đánh giá trên **cùng tập Test**.

## 4. Ôn cách đọc Confusion Matrix

Giả sử trên 100 thời điểm kiểm thử: 24 lần quá tải được phát hiện (**TP**), 6 lần quá tải bị bỏ sót (**FN**), 10 lần bình thường bị cảnh báo nhầm (**FP**) và 60 lần bình thường được nhận đúng (**TN**).

| Nhãn thực tế | Dự báo bình thường | Dự báo quá tải |
|---|---:|---:|
| Bình thường | TN = 60 | FP = 10 |
| Quá tải | FN = 6 | TP = 24 |

$$\mathrm{Accuracy}=\frac{24+60}{100}=84\%$$

$$\mathrm{Precision}=\frac{24}{24+10}\approx70.6\%$$

$$\mathrm{Recall}=\frac{24}{24+6}=80\%$$

$$\mathrm{F1}=\frac{2\times24}{2\times24+10+6}=75\%$$

**Mẹo nhớ:** Precision = “báo động rồi thì có đúng không?”; Recall = “có sự cố thật thì có tìm ra không?”. Trong hệ thống chống quá tải, giảm FN đôi khi quan trọng hơn việc tăng Accuracy chung, nhưng có thể phải chấp nhận nhiều FP hơn.

## 5. Cùng Accuracy 90%, nhưng hai hệ thống khác hẳn nhau

Giả sử có 100 khoảng thời gian, gồm **20 khoảng quá tải thật** và **80 khoảng bình thường**. Hai cách cảnh báo cho cùng Accuracy, nhưng khác cách mắc lỗi:

| Kết quả | Cách A | Cách B |
|---|---:|---:|
| TP | 18 | 10 |
| FN | 2 | 10 |
| FP | 8 | 0 |
| TN | 72 | 80 |
| Accuracy | **90%** | **90%** |
| Precision | $18/26\approx69.2\%$ | $10/10=100\%$ |
| Recall | $18/20=90\%$ | $10/20=50\%$ |

**Vì sao dùng Confusion Matrix?** Accuracy giống nhau đã che mất việc cách B bỏ sót **một nửa** số lần quá tải. **Kết quả nói gì?** Cách A phát hiện được nhiều nguy cơ hơn nhưng phải xử lý tám lần báo nhầm. **Khi không nên chỉ dùng Accuracy?** Khi lớp quá tải hiếm hoặc chi phí bỏ sót và báo nhầm chênh lệch nhiều.

**Liên hệ mạng máy tính:** Hệ thống tự động mở rộng Server có thể chấp nhận một số lần tăng tài nguyên không cần thiết (FP), nhưng nếu mở quá nhiều lại tốn chi phí. Vì vậy cần xem *khả năng phát hiện* và *chi phí tài nguyên* cùng nhau.

> **Lưu ý về dữ liệu:** Feature dự báo “sắp quá tải” phải là thông tin đã có **trước** thời điểm quá tải. Lấy CPU sau khi sự cố xảy ra làm Feature có thể khiến kết quả Test đẹp giả tạo.

## Một chuyện vui để nhớ False Negative trong dự báo quá tải

Một nhóm kỹ thuật có “thầy bói máy chủ” luôn đáp: **“Server ổn, cứ mở livestream!”**. Trong 100 khoảng thời gian có 20 khoảng quá tải thật, bạn ấy nói “ổn” cả 100. Accuracy là 80%, nhưng TP=0, FN=20, **Recall quá tải bằng 0%**. Vừa đến lúc đông người xem nhất, hệ thống mới lộ điểm yếu.

**Điều cần ghi nhớ:** 80% đúng chung không chứng minh khả năng cảnh báo quá tải. Hãy đọc Recall, FN và P95 khi hệ thống đông người, không đánh đồng chỉ số ML với chất lượng phục vụ thật.

## Ghi nhớ Chương 2

TCP cần **framing**, UDP cần chú ý mất/trùng/thứ tự, concurrency giúp quản lý I/O. Decision Tree minh họa cách mạng tạo ra **Feature → Prediction**, còn Confusion Matrix giúp đánh giá dự báo chứ không chỉ xem độ chính xác tổng thể.
