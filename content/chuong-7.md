# Chương 7. Hiệu năng, an toàn và vận hành Internet thông minh

## 1. Dịch vụ “tốt” cần nhiều hơn một mô hình ML tốt

Dịch vụ Internet có thể đưa ra dự báo đúng, nhưng người dùng vẫn khó chịu vì phản hồi chậm, không truy cập được hoặc dữ liệu bị lộ. Vì vậy cần đánh giá ít nhất ba mặt: **chất lượng ML**, **chất lượng dịch vụ** và **an toàn vận hành**.

| Nhóm | Chỉ số thường gặp | Câu hỏi |
|---|---|---|
| ML | Precision, Recall, F1, MAE | Mô hình dự báo tốt không? |
| Hiệu năng | Throughput, Goodput, Mean, P95 | Dịch vụ đủ nhanh không? |
| Tin cậy | SLI, SLO, Error Budget, Burn Rate | Có đạt mục tiêu chất lượng không? |
| An toàn | Kiểm thử AuthN/AuthZ, lỗi nghiêm trọng | Quyền và dữ liệu có được bảo vệ không? |

## 2. SLI, SLO, SLA: ba từ dễ nhầm

**SLI (Service Level Indicator)** là chỉ số đo chất lượng dịch vụ. Ví dụ: tỷ lệ yêu cầu trả HTTP 200 trong không quá 200 ms.

**SLO (Service Level Objective)** là mức mục tiêu, ví dụ ít nhất 99% yêu cầu đạt SLI trong khoảng thời gian đã xác định.

**SLA (Service Level Agreement)** là thỏa thuận cam kết giữa các bên; có thể gắn điều khoản khi không đạt.

Nếu trong 2.000 yêu cầu có 1.997 đạt:

$$\mathrm{SLI}=\frac{1997}{2000}\times100\%=99.85\%$$

Ngân sách lỗi với SLO 99% là $2000\times(1-0.99)=20$ yêu cầu không đạt. Vì có 3 yêu cầu không đạt, **Burn Rate = 3/20 = 0,15** trong cửa sổ minh họa.

> **Phân biệt:** “Tỷ lệ lỗi = 0,15%” khác với “Burn Rate = 0,15 lần”. Burn Rate so tốc độ tiêu thụ ngân sách lỗi với mức cho phép; không phải phần trăm lỗi.

## 3. Nhìn kết quả giả lập theo giờ bình thường và cao điểm

| Nhóm | Yêu cầu | Không đạt | SLI | Burn Rate |
|---|---:|---:|---:|---:|
| Normal | 2.000 | 3 | 99,85% | 0,15 |
| Peak | 2.000 | 270 | 86,50% | 13,50 |
| Cả hai | 4.000 | 273 | 93,175% | 6,825 |

![Tỷ lệ yêu cầu không đạt ở hai nhóm tải](assets/figures/slo_burn.svg)

Nếu chỉ nhìn thời gian trung bình, một số trường hợp trễ quá 200 ms hoặc timeout có thể bị che khuất. Khi tính SLI phải xác định rõ **mẫu số yêu cầu thuộc phạm vi**, không bỏ các yêu cầu thất bại chỉ vì chúng khó đo.

## 4. Authentication khác Authorization

**Authentication (AuthN):** Người yêu cầu là ai? **Authorization (AuthZ):** Người đó được phép làm gì trên đối tượng cụ thể này?

| Mã HTTP trong ví dụ | Tình huống |
|---|---|
| `200` | Có quyền, truy cập thành công |
| `401` | Thiếu hoặc sai thông tin xác thực |
| `403` | Đã xác thực nhưng không đủ quyền |
| `404` | Không có tài nguyên hoặc cố ý không tiết lộ sự tồn tại |
| `422` | Dữ liệu không đúng lược đồ đầu vào |

Ví dụ notebook kiểm thử **7/7 tình huống** quyền đọc cảm biến bằng token giả trong môi trường cục bộ. Đây không phải hệ thống xác thực sản xuất.

## 5. Phát hiện hành vi rủi ro: luật hay Random Forest?

Trong Ví dụ 7.3, mỗi cửa sổ có số lần đăng nhập sai, số yêu cầu và số thao tác bị từ chối. Một luật chỉ dựa vào một đặc trưng; Random Forest dùng ba đặc trưng để phân loại.

Trên cùng 900 cửa sổ Test mô phỏng:

| Chỉ số | Luật ngưỡng | Random Forest |
|---|---:|---:|
| TP | 34 | 77 |
| FP | 14 | 9 |
| FN | 52 | 9 |
| TN | 800 | 805 |
| Precision | 70,8% | 89,5% |
| Recall | 39,5% | 89,5% |
| F1 | 50,7% | 89,5% |

![Precision, Recall, F1 của hai phương pháp mô phỏng](assets/figures/risk_rule_rf.svg)

Cả hai phương pháp được chọn ngưỡng bằng Validation trước khi đánh giá trên Test. Trên dữ liệu mô phỏng này, Random Forest bỏ sót ít hơn rõ rệt. Không được suy ra rằng mô hình đã đủ tin cậy để phòng vệ trong môi trường thực tế.

**Nhắc lại:** FP là cửa sổ bình thường bị báo nhầm, FN là cửa sổ có rủi ro bị bỏ sót. Tùy nghiệp vụ, chi phí bỏ sót có thể cao gấp nhiều lần chi phí kiểm tra nhầm.

## 6. Canary và Release Gate: phát hành không phải trò may rủi

**Canary** là cho một phần lưu lượng sử dụng phiên bản mới trước khi mở rộng. **Release Gate** so kết quả kiểm tra với các điều kiện đã định trước.

| Tình huống | Quyết định minh họa |
|---|---|
| Chưa đủ 1.000 mẫu và không có lỗi nghiêm trọng | HOLD |
| Đủ mẫu, tỷ lệ không đạt không quá 1%, P95 không quá 200 ms, kiểm tra quan trọng đạt | PROMOTE |
| Có lỗi phân quyền nghiêm trọng hoặc mô hình không đạt yêu cầu | ROLLBACK |
| Đủ mẫu nhưng lỗi quá nhiều hoặc P95 vượt ngưỡng | ROLLBACK |

**PROMOTE** chỉ sang bước mở rộng tiếp theo, không phải bật ngay cho tất cả người dùng. **ROLLBACK** mã chương trình không nhất thiết tự khôi phục dữ liệu đã ghi.

## 7. Hình dung vòng đời hoàn chỉnh

Từ các chương trước: dữ liệu đi vào API; hệ thống lưu vết; mô hình ML dự báo; SLI/P95 cho biết dịch vụ có đáp ứng; kiểm tra quyền xác nhận an toàn; Release Gate mới quyết định tiến lên, giữ nguyên hay quay lui.

**Ví dụ vui:** Một ứng dụng hẹn hò dự báo lời nhắn “Tối nay mình bận” có nghĩa là “thật sự bận” với Accuracy 99% nhưng mất 20 giây mới trả lời. Dù mô hình có hay đến mấy, có lẽ người dùng đã... tự đoán xong. Đây chỉ là phép ví von: ML không thể đọc suy nghĩ hoặc xác định tình cảm của một người từ một tin nhắn.

## 8. Accuracy cao nhưng vẫn bỏ sót: bài học cuối về ML

Trong Ví dụ 7.3, có **86 cửa sổ có rủi ro thật** và **814 cửa sổ bình thường**. Tính Accuracy:

$$\mathrm{Accuracy}_{Rule}=\frac{34+800}{900}\approx92.7\%$$

$$\mathrm{Accuracy}_{RF}=\frac{77+805}{900}=98.0\%$$

Thử nhìn sâu hơn: **Rule có Accuracy đến 92,7% nhưng Recall chỉ 39,5%** — nghĩa là nó bỏ sót 52 trong 86 cửa sổ rủi ro. Đây là ví dụ thực tế về mặt phương pháp cho thấy Accuracy dễ đánh lừa khi lớp dương hiếm.

| Chỉ số bổ sung | Rule | Random Forest |
|---|---:|---:|
| FNR — bỏ sót trong các rủi ro thật | $52/86\approx60.5\%$ | $9/86\approx10.5\%$ |
| FPR — báo nhầm trong các cửa sổ bình thường | $14/814\approx1.7\%$ | $9/814\approx1.1\%$ |

**Vì sao dùng?** Accuracy chỉ đếm đúng/sai chung, còn FNR/FPR làm rõ kiểu lỗi. **Kết quả nói gì?** Random Forest tốt hơn trong tập mô phỏng đã kiểm tra, nhưng vẫn có chín cửa sổ rủi ro bị bỏ sót. **Khi không nên chỉ dùng F1?** Khi ra quyết định triển khai: cần xem quyền truy cập, độ trễ P95, SLI, chi phí xử lý cảnh báo và cơ chế rollback.

**Tình huống vui:** Một ứng dụng dự báo “cuộc họp nào có thể thay bằng email” đúng phần lớn lần, nhưng đôi khi đề nghị hủy nhầm một cuộc họp cực kỳ quan trọng. Chỉ số trung bình tốt không tự động làm quyết định đó an toàn.

## Ví dụ trong văn phòng: “triển khai nhanh thôi, không sao đâu!”

Một phiên bản chatbot hỗ trợ nhân viên có **F1 cảnh báo rủi ro = 0,93**. Người phát triển rất muốn phát hành ngay. Nhưng trong thử nghiệm canary, P95 lên 3 giây, một API cho phép đọc dữ liệu không thuộc quyền và nhiều yêu cầu thất bại. **F1 của ML cao không xóa được lỗi quyền và chất lượng dịch vụ thấp.**

Hãy xem như đi thi lái xe: một người trả lời đúng 93% câu hỏi lý thuyết nhưng vẫn vượt đèn đỏ trong bài thực hành thì không thể chỉ nhìn điểm lý thuyết rồi kết luận lái an toàn. Đây là ví dụ so sánh cách ra quyết định, không phải quy trình cấp phép.

**Bài học:** đánh giá ML bằng Precision/Recall/F1; đánh giá dịch vụ bằng SLI/P95; đánh giá an toàn bằng kiểm tra quyền và chính sách. Quyết định phát hành phải kết hợp các điều kiện đã thống nhất.

## Ghi nhớ Chương 7

**F1 cao không bảo đảm API nhanh; P95 thấp không bảo đảm dự báo đúng; token hợp lệ không có nghĩa được đọc mọi dữ liệu.** Muốn triển khai an toàn phải kiểm tra đồng thời mô hình, dịch vụ, quyền và khả năng quay lui.
