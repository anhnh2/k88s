# Chương 4. Trí tuệ nhân tạo và Machine Learning trong ứng dụng Internet

Đây là chương nền tảng. Các chương khác sử dụng lại kiến thức của chương này trong những tình huống mạng, IoT, dịch vụ và vận hành.

## 1. Machine Learning học cái gì?

**Machine Learning (ML)** là cách xây dựng mô hình từ dữ liệu để tìm quy luật phục vụ dự báo hoặc quyết định. Mô hình không “hiểu” dữ liệu theo cách con người hiểu; nó học từ các mẫu và giả định của bài toán.

| Khái niệm | Hiểu đơn giản | Ví dụ |
|---|---|---|
| Sample | Một bản ghi | Một phút hoạt động Server |
| Feature | Thông tin đầu vào | CPU, số yêu cầu, hàng đợi |
| Target/Label | Điều cần dự báo | Độ trễ 65 ms / nguy cơ quá tải = 1 |
| Train | Học quy luật | Dữ liệu trước đây |
| Validation | Thử lựa chọn mô hình, ngưỡng | Chọn ngưỡng F1 tốt nhất |
| Test | Kiểm tra cuối cùng | Dữ liệu chưa dùng để chọn mô hình |
| Baseline | Phương án đơn giản làm mốc | Dự báo bằng trung bình/giá trị gần nhất |

**Lỗi thường gặp:** Vô tình sử dụng dữ liệu Test để chọn ngưỡng hoặc chọn mô hình, rồi vẫn báo kết quả Test là khách quan. Đó là **data leakage** trong đánh giá.

## 2. Ba nhóm bài toán thường gặp

**Regression (hồi quy):** Dự báo con số liên tục, như thời gian đáp ứng 78 ms, nhiệt độ 25,2°C hoặc tải 73 Mbit/s. Đánh giá bằng MAE, RMSE, R²... tùy mục tiêu.

**Classification (phân loại):** Dự báo lớp, như “bình thường/sự cố”, “spam/không spam”. Đánh giá bằng Confusion Matrix, Precision, Recall, F1... Cần định nghĩa lớp dương.

**Clustering (phân cụm):** Tự tìm các nhóm dữ liệu tương tự nhau, như nhóm giờ thấp tải/cao tải. K-means không tự nói cụm nào “xấu”; con người phải xem đặc điểm và bối cảnh.

## 3. Đọc Confusion Matrix trước khi thuộc công thức

Quy ước **lớp 1 là có sự cố**, lớp 0 là bình thường. Với 100 phiên hoạt động:

| Thực tế \ Dự đoán | Bình thường (0) | Có sự cố (1) |
|---|---:|---:|
| Bình thường (0) | **TN = 60** | **FP = 10** |
| Có sự cố (1) | **FN = 6** | **TP = 24** |

**TP (True Positive):** Báo đúng một sự cố. **TN (True Negative):** Nhận đúng một trường hợp bình thường. **FP (False Positive):** Báo nhầm. **FN (False Negative):** Bỏ sót sự cố.

$$\mathrm{Accuracy}=\frac{TP+TN}{TP+TN+FP+FN}=84\%$$

$$\mathrm{Precision}=\frac{TP}{TP+FP}\approx70.6\%$$

$$\mathrm{Recall}=\frac{TP}{TP+FN}=80\%$$

$$\mathrm{F1}=\frac{2TP}{2TP+FP+FN}=75\%$$

**Precision** đánh giá độ đáng tin của các cảnh báo; **Recall** đánh giá khả năng tìm hết sự cố; **F1** kết hợp hai chỉ số theo trung bình điều hòa. Accuracy tính cả TN, nên dễ gây hiểu nhầm trong dữ liệu mất cân bằng.

### Tình huống dễ nhớ: chuông báo bánh biến mất

Ở ký túc xá, chiếc camera theo dõi khay bánh: **báo có bánh bị lấy = lớp 1**. Có bốn khả năng: bánh mất/camera báo (TP); bánh còn/camera báo (FP); bánh mất/camera im (FN); bánh còn/camera im (TN). Đọc một phút rồi nhìn hình:

![Câu chuyện bốn ô TP, FP, FN, TN](assets/figures/bon-o-banh-bien-mat.svg)

Điều đáng nhớ không chỉ là tên các ô, mà là **ai chịu hậu quả của dự báo sai**: FP khiến cả phòng chạy đi tìm “thủ phạm” khi chẳng có chuyện gì; FN khiến chủ bánh không được cảnh báo. Trong hệ thống thật, phải phân biệt hành vi được quan sát với suy đoán về người gây ra sự cố.

Từ bốn ô này có thể suy ra Accuracy, Precision, Recall, F1, FPR, FNR. Nếu chỉ muốn ôn kỹ cách đổi mẫu số và các trường hợp vui khác, mở **[Sổ tay ML](#ml/ml-a-bon-o-nen-tang-confusion-matrix)**.

## 4. Accuracy cao chưa chắc tốt

Giả sử 1.000 giao dịch, 50 gian lận, 950 hợp lệ. Mô hình **luôn nói “không gian lận”** đạt:

$$\mathrm{Accuracy}=\frac{950}{1000}=95\%$$

Nhưng **Recall = 0%**: nó không phát hiện được một gian lận nào. Hơn nữa, nếu không phát ra cảnh báo nào thì Precision có mẫu số bằng 0; phải ghi rõ quy ước của thư viện khi báo cáo.

> **Bài học:** Trong bài toán hiếm, hãy xem số TP, FP, FN, TN; sau đó mới đọc Precision, Recall, F1, FPR và chi phí nghiệp vụ. Không nên khoe “95% chính xác” khi bỏ sót toàn bộ sự cố.

## 5. Đánh giá hồi quy bằng sai số có đơn vị

Giả sử dự báo tải tại ba thời điểm:

| Thực tế (Mbit/s) | Dự báo | Sai số tuyệt đối |
|---:|---:|---:|
| 50 | 53 | 3 |
| 70 | 65 | 5 |
| 80 | 84 | 4 |

$$\mathrm{MAE}=\frac{3+5+4}{3}=4\ \mathrm{Mbit/s}$$

MAE cho biết trung bình sai lệch tuyệt đối bao nhiêu **theo đúng đơn vị của biến mục tiêu**. RMSE phạt các sai số lớn mạnh hơn; không nên so MAE với F1 vì chúng đo hai vấn đề khác nhau.

### Ví dụ cùng F1 nhưng không cùng hậu quả

Trong 140 phiên giám sát gồm 40 phiên có sự cố, bộ A có TP=20, FP=5, FN=20; bộ B có TP=32, FP=32, FN=8. Cả hai đều có **F1 ≈ 61,5%** nhưng A báo oan ít, B bỏ sót ít. Nếu bỏ sót gây mất điện cả phân xưởng, ưu tiên một bộ cảnh báo có thể khác với hệ thống mà mỗi cảnh báo nhầm phải dừng dây chuyền.

**Cách tự học:** Trước khi kết luận F1 của mô hình nào tốt, hãy đọc **FP và FN bằng con số tuyệt đối**; hỏi nhầm một lần hoặc bỏ sót một lần khiến ai phải làm gì.

## 6. Ngưỡng dự báo thay đổi điều gì?

Mô hình có thể trả điểm nguy cơ từ 0 tới 1. Với ngưỡng 0,3, thường có nhiều mẫu được cảnh báo hơn so với ngưỡng 0,7. Khi giảm ngưỡng, **Recall có xu hướng tăng** nhưng cảnh báo nhầm cũng có thể tăng. Kết quả thực tế phụ thuộc phân bố điểm và nhãn.

**Nguyên tắc:** Dùng Train để học; Validation để chọn ngưỡng và điều chỉnh; Test để đánh giá cuối cùng một lần trên cùng điều kiện. Không chọn ngưỡng theo Test rồi dùng lại Test làm bằng chứng khách quan.

## 7. Hình minh họa từ thực hành

![Minh họa Precision và Recall khi ngưỡng cảnh báo thay đổi](assets/figures/threshold_tradeoff.svg)

Đồ thị dùng **một bộ số minh họa sư phạm** để giải thích hướng đánh đổi, không phải số đo từ một mô hình được triển khai thực tế. Hãy chú ý đường Precision/Recall có thể không đơn điệu tuyệt đối trên từng mẫu nhỏ.

## 8. K-means và phát hiện bất thường

K-means nhóm những điểm dữ liệu gần nhau theo thước đo khoảng cách đã lựa chọn. Đặc trưng có thang đo khác nhau thường cần chuẩn hóa để biến có đơn vị lớn không chi phối khoảng cách. **Silhouette Score** có thể hỗ trợ đọc độ tách cụm, nhưng cụm đẹp không mặc nhiên có giá trị nghiệp vụ.

Isolation Forest tập trung phát hiện điểm khác biệt so với mẫu hình thông thường. Một giao dịch hiếm, một lần nhiệt độ tăng hoặc một người nhắn tin lúc 2 giờ sáng đều có thể khác thường; **khác thường không tự động có nghĩa nguy hiểm**.

## 9. Cùng một công thức, ba nghề nghiệp khác nhau

Giữ nguyên ma trận nhầm lẫn **TP = 24, FP = 10, FN = 6, TN = 60**; chỉ thay cách định nghĩa lớp dương và hậu quả nghiệp vụ:

| Bối cảnh | Lớp dương (1) | FP — báo nhầm | FN — bỏ sót | Cần ưu tiên xem |
|---|---|---|---|---|
| Ngân hàng | Giao dịch gian lận | Chặn nhầm giao dịch tốt | Để lọt gian lận | Precision, Recall, chi phí |
| Nhà máy | Thiết bị cần bảo trì | Gọi thợ không cần thiết | Máy hỏng không được kiểm tra | Recall, FNR, thời gian dừng |
| Hộp thư | Email là spam | Đưa thư quan trọng vào spam | Spam lọt hộp thư | Precision, FPR và tác động |

Các công thức đều vẫn cho Accuracy 84%, Precision 70,6%, Recall 80%, F1 75%. **Nhưng cùng một điểm số không tự động tạo ra cùng một quyết định tốt**, vì hậu quả của FP/FN khác nhau.

### Cách học nhanh một chỉ số trong ba câu

**Câu 1 — Dùng để làm gì?** Recall giúp xem trong số các sự cố thật, bao nhiêu sự cố đã được nhận ra.

**Câu 2 — Kết quả có nghĩa gì?** Recall 80% nghĩa là tìm được 24 trong 30 trường hợp thật và còn 6 trường hợp bị bỏ sót.

**Câu 3 — Khi nào không dùng riêng?** Không nên chỉ tối đa Recall nếu một cảnh báo nhầm có thể gây hậu quả lớn: ví dụ khóa tài khoản của người dùng thật hoặc từ chối nhầm thanh toán.

> **Ví dụ hài hước:** Ứng dụng gắn nhãn những tin nhắn “Ừ, để anh xem” thành “sẽ thực hiện việc đó”. Một kết quả Precision cao cũng chỉ nói mô hình đoán đúng *nhãn hành động quan sát được* trong bộ dữ liệu đã định nghĩa; không chứng minh mô hình đọc được suy nghĩ hay lời hứa của ai đó.

## Ghi nhớ Chương 4

Trước khi tin một con số ML, hãy hỏi: **Bài toán hồi quy hay phân loại? Lớp dương là gì? Train/Validation/Test đã tách đúng chưa? Có baseline không? Đã chọn metric phù hợp chưa?** Nếu quên công thức, vào mục **Sổ tay ML** để tra ngay.
