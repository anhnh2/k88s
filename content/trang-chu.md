# Sổ tay Công nghệ và lập trình Internet

**Học lý thuyết và ứng dụng Machine Learning — 7 chương, một địa chỉ truy cập.**

Sổ tay này dành cho những lúc cần mở điện thoại để nhớ nhanh một khái niệm, đọc lại một công thức hoặc xem cách một kết quả học máy được dùng trong hệ thống Internet. Đây **không phải bản thay thế** cho giáo trình, slide và các notebook Google Colab. Nội dung được biên tập từ học liệu thực hành, với cách giải thích gần gũi hơn và rất ít mã lập trình.

> **Cách học:** Chọn một chương; bắt đầu từ tình huống thực tế, xem bảng hoặc hình minh họa, tự giải thích kết quả bằng lời, rồi đọc mục “Ghi nhớ”. Nếu quên một chỉ số, mở **Sổ tay ML** và tra cứu ngay.

## Bảy chương học

| Chương | Chủ đề | Câu hỏi sẽ trả lời |
|---|---|---|
| **1** | Kiến trúc ứng dụng Internet | Vì sao dịch vụ có thể trả lời đúng nhưng chậm? Bất thường khác lỗi rõ ràng thế nào? |
| **2** | Lập trình giao tiếp mạng | TCP/UDP, xử lý đồng thời và Decision Tree hỗ trợ hệ thống ra sao? |
| **3** | Dịch vụ phân tán và API | Làm thế nào đưa dự báo ML vào API mà không mất tính nhất quán dữ liệu? |
| **4** | AI và Machine Learning | Học, dự đoán, đánh giá mô hình; TP/TN/FP/FN; MAE, F1, ngưỡng và dữ liệu |
| **5** | Cloud, Edge, IoT, Digital Twin | Số đo đi đâu, bản sao số giúp gì, vì sao Edge và Cloud phải đánh đổi? |
| **6** | NFV, SFC và điều phối | Chọn đường, cấp phát tài nguyên; ML dự báo tải nhưng ai quyết định cấp phát? |
| **7** | Hiệu năng và an toàn vận hành | Dịch vụ nhanh có đủ tốt chưa? Có nên triển khai phiên bản mới không? |

## Một ý tưởng xuyên suốt

**Dữ liệu → mô hình / quy tắc → kết quả → chỉ số đánh giá → quyết định của hệ thống.**

**Mỗi lần tra cứu một chỉ số, hãy nhớ ba câu:** (1) Dùng nó để trả lời câu hỏi gì? (2) Với con số đang có, giải thích bằng lời thế nào? (3) Trong trường hợp nào không nên chỉ nhìn chỉ số đó? Cùng một công thức sẽ xuất hiện ở nhiều chương để học viên gặp lại trong các nghề nghiệp và tình huống khác nhau.

Ví dụ: Cảm biến gửi số đo nhiệt độ; mô hình dự báo nhiệt độ; chương trình tính sai lệch để phát cảnh báo; Precision và Recall cho biết cảnh báo đáng tin tới đâu; người vận hành hoặc chính sách an toàn mới quyết định hành động.

## Tra nhanh một chỉ số ML

Nhấn vào tên chỉ số để đọc ngay định nghĩa, công thức, ví dụ và trường hợp không nên dùng riêng. Các đường dẫn đều mở **bên trong cùng website**.

| Muốn xem nhanh | Mở phần giải thích |
|---|---|
| Bốn loại dự báo đúng/sai | [Confusion Matrix, TP, TN, FP, FN](#ml/ml-a-bon-o-nen-tang-confusion-matrix) |
| Tỷ lệ đúng chung | [Accuracy](#ml/ml-1-accuracy-ty-le-du-doan-dung-chung) |
| Trong các cảnh báo, bao nhiêu đúng? | [Precision](#ml/ml-2-precision-do-chinh-xac-cua-cac-canh-bao) |
| Trong các sự cố thật, phát hiện được bao nhiêu? | [Recall](#ml/ml-3-recall-sensitivity-tpr-ty-le-phat-hien-su-co-that) |
| Cân bằng Precision và Recall | [F1](#ml/ml-4-f1-score-can-bang-precision-va-recall) |
| Tỷ lệ báo nhầm trong nhóm bình thường thật | [FPR](#ml/ml-fpr-false-positive-rate) |
| Sai số dự báo con số | [MAE](#ml/ml-mae-mean-absolute-error) |
| Khi nào không nên dùng riêng một metric? | [Bảng tra những bẫy thường gặp](#ml/ml-bang-tra-khi-nao-khong-dung-mot-minh) |

## Học trong ba phút: một câu chuyện, một công thức, một giới hạn

Ví dụ, hãy tưởng tượng **camera ký túc xá báo mất bánh**. Khi bánh đã bị lấy và camera báo: **TP**; bánh còn mà báo: **FP**; bánh mất nhưng không báo: **FN**; bánh vẫn còn và không báo: **TN**. Từ cùng câu chuyện, ta có thể học:

- **Precision:** trong những lần chuông reo, bao nhiêu lần bánh thật sự mất?
- **Recall:** trong những lần bánh thật sự mất, chuông đã kêu bao nhiêu lần?
- **F1:** tóm tắt Precision và Recall, nhưng không cho biết mọi hậu quả của báo nhầm/bỏ sót.

![Minh họa bốn ô từ tình huống bánh bị mất](assets/figures/bon-o-banh-bien-mat.svg)

Chọn **[Sổ tay ML](#ml/ml-a-bon-o-nen-tang-confusion-matrix)** để đọc tình huống có số liệu, công thức và những điểm dễ nhầm.

## Bắt đầu từ đâu?

- Đọc **Chương 4** nếu muốn hiểu ML cơ bản một cách có hệ thống.
- Mở **Sổ tay ML** nếu đang nhầm Precision với Recall, FPR với Precision, hoặc MAE với F1.
- Đọc **Chương 5–7** nếu muốn hiểu cách những chỉ số đó được áp dụng trong một hệ thống Internet.
- Chương 1–3 giúp kết nối dữ liệu, mạng, API và ứng dụng trước khi bước vào ML.

> **Lưu ý về số liệu:** Nhiều bảng biểu và đồ thị trong sổ tay xuất phát từ dữ liệu **mô phỏng phục vụ giảng dạy**. Không suy ra hiệu năng của sản phẩm, bệnh viện, ngân hàng hay hạ tầng thực tế từ những ví dụ này.
