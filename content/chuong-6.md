# Chương 6. NFV, SFC và điều phối thông minh

## 1. Chức năng mạng không nhất thiết là một hộp phần cứng

**SDN** tách logic điều khiển khỏi việc chuyển tiếp lưu lượng. **NFV** triển khai những chức năng mạng bằng phần mềm trên hạ tầng tài nguyên dùng chung. Một **VNF** có thể là firewall, IDS hoặc cân bằng tải. **SFC (Service Function Chaining)** xác định thứ tự đi qua các chức năng, ví dụ Firewall → IDS → đích.

Không nên đồng nhất SDN với NFV: SDN giúp điều khiển đường đi; NFV giúp triển khai chức năng. Bộ điều phối cần xét CPU, băng thông, độ trễ và chi phí.

## 2. Vì sao chọn đường đi cần biết cả băng thông?

Trong đồ thị mô phỏng bốn nút A–B–C–D của notebook:

| Nhu cầu băng thông | Đường được chọn | Độ trễ |
|---|---|---:|
| 4 Mbit/s | A–B–C–D | 6 ms |
| 7 Mbit/s | A–B–D | 7 ms |
| 9 Mbit/s | Không có đường khả thi | — |

Dijkstra có thể tìm đường ngắn theo độ trễ **sau khi lọc các cạnh không đủ băng thông**. Đường ngắn nhất về khoảng cách không hữu ích nếu không đáp ứng được nhu cầu truyền.

## 3. Đặt hai VNF: phương án rẻ chưa chắc hợp lệ

Giả sử VNF đầu cần 2 vCPU, VNF tiếp theo cần 3 vCPU; host B có 4 vCPU, host C có 5 vCPU. Các cách đặt lên B/C cần được kiểm tra cùng đường nối và giới hạn trễ.

| Giới hạn độ trễ | Phương án phù hợp được chọn | Chi phí giả định | Trễ |
|---|---|---:|---:|
| 8 ms | B–C | 7 | 8 ms |
| 10 ms | C–C | 5 | 9 ms |

Nếu chỉ chọn chi phí 5 khi giới hạn trễ là 8 ms, hệ thống sẽ vi phạm yêu cầu. Cần kiểm tra tính khả thi trước, rồi mới tối ưu chi phí.

## 4. Đọc kết quả điều phối: Acceptance Ratio không phải Accuracy

Trong Ví dụ 6.3, ba phương pháp nhận cùng chuỗi 125 yêu cầu mô phỏng:

| Phương pháp | Nhận | Acceptance Ratio | Chi phí/đơn nhận | Độ trễ TB |
|---|---:|---:|---:|---:|
| Random | 50 | 40,0% | 14,78 | 12,44 ms |
| Greedy | 37 | 29,6% | 9,11 | 12,78 ms |
| GA-Repair | 71 | 56,8% | 13,72 | 11,08 ms |

![Tỷ lệ tiếp nhận của ba phương pháp điều phối](assets/figures/nfv_acceptance.svg)

**Acceptance Ratio (AR)** = số yêu cầu dịch vụ được tiếp nhận / tổng yêu cầu. Đây là chỉ số **điều phối**, không phải Accuracy của mô hình ML. Greedy có tổng chi phí thấp hơn một phần vì nhận ít yêu cầu hơn; so tổng chi phí mà bỏ qua số yêu cầu nhận sẽ gây hiểu nhầm.

Đồng thời, GA-Repair trong ví dụ có ngân sách tìm kiếm lớn hơn. Kết quả này không chứng minh GA luôn tốt hơn trên mọi mạng.

## 5. ML dự báo tải, chính sách quyết định số instance

Ví dụ 6.4 sử dụng chuỗi tải mạng, chia **Train/Validation/Test theo thời gian**. Hai cách dự báo:

- **Persistence:** dùng tải gần nhất làm dự báo cho bước tiếp theo.
- **Random Forest:** kết hợp nhiều cây quyết định, học từ tải trước đó và các thông tin thời gian.

Trên 300 bước Test mô phỏng: MAE Persistence là **5,21 Mbit/s**, Random Forest là **3,37 Mbit/s**. Random Forest dự báo sát hơn trong thực nghiệm này.

Tuy nhiên, **dự báo không tự cấp phát tài nguyên**. Ví dụ tải dự báo 73 Mbit/s, biên dự phòng 8 Mbit/s, mỗi instance xử lý 20 Mbit/s:

$$n=\left\lceil\frac{73+8}{20}\right\rceil=5$$

Năng lực chuẩn bị là 100 Mbit/s. Nếu dự báo thiếu có thể gây quá tải, nếu dự báo dư kéo dài có thể tốn chi phí. Cần đánh giá **tỷ lệ thiếu** và **mức cấp dư**, không chỉ MAE.

## 6. Cùng dự báo tải, hai kiểu đánh giá

Để ôn phân loại, ta có thể định nghĩa “tải cao thật” là tải thực tế từ **80 Mbit/s**. Sau đó lấy tải dự báo để phát cảnh báo tại một ngưỡng giả định. Khi giữ nguyên định nghĩa sự kiện thật và đổi ngưỡng cảnh báo, TP, FP, FN có thể thay đổi.

| Ngưỡng phát cảnh báo | TP | FP | FN | Precision | Recall |
|---|---:|---:|---:|---:|---:|
| 75 Mbit/s | 88 | 72 | 2 | 55,0% | 97,8% |
| 80 Mbit/s | 72 | 39 | 18 | 64,9% | 80,0% |

Đây là ví dụ của **trade-off Precision–Recall**. Sự kiện thật giữ nguyên; chỉ quyết định “phát cảnh báo khi nào” thay đổi. Trên hệ thống thật, lựa chọn ngưỡng phải thực hiện ở Validation, không dựa vào Test.

## 7. Tính thêm các chỉ số để hiểu đánh đổi ngưỡng

Trong bảng vừa xem, Test có **300 bước**, gồm **90 bước tải cao thật** và **210 bước bình thường**. Từ TP, FP, FN có thể tính $TN=210-FP$.

| Chỉ số | Ngưỡng 75 Mbit/s | Ngưỡng 80 Mbit/s |
|---|---:|---:|
| TN | 138 | 171 |
| Accuracy | $(88+138)/300\approx75.3\%$ | $(72+171)/300=81.0\%$ |
| Specificity | $138/210\approx65.7\%$ | $171/210\approx81.4\%$ |
| F1 | $176/(176+72+2)=70.4\%$ | $144/(144+39+18)\approx71.6\%$ |

**Vì sao xem nhiều metric?** Ngưỡng 80 làm Accuracy và Precision cao hơn nhưng Recall giảm từ 97,8% xuống 80,0%. **Kết quả nói gì?** Chọn một ngưỡng là chọn cách đánh đổi *bỏ sót* và *báo nhầm*, không chỉ chọn con số F1 đẹp nhất. **Khi không nên dùng Test để chọn?** Khi đây là bước thiết kế ngưỡng vận hành: phải chọn trên Validation rồi mới báo kết quả Test.

**Liên hệ một dịch vụ bán vé:** “Khách truy cập nhiều” có thể là nhu cầu thật chứ không phải tấn công. ML dự báo tải cao giúp chuẩn bị năng lực; không thể chỉ vì điểm nguy cơ cao mà tự động chặn toàn bộ người mua vé.

## Ví dụ dễ nhớ: đặt taxi quá ít hay quá nhiều?

Hãy xem dự báo tải mạng như dự báo số xe taxi cần điều đến một khu vực. **Gọi quá ít xe** khiến khách phải đợi (tương tự cấp thiếu băng thông); **gọi quá nhiều xe** khiến xe đứng không (tương tự cấp dư tài nguyên). MAE dự báo nhu cầu có thể thấp, nhưng một vài thời điểm cao điểm vẫn gây thiếu nghiêm trọng.

Chính sách điều phối vì thế cần xem song song **MAE/RMSE**, tỷ lệ thiếu và mức cấp dư. Khi chuyển dự báo tải thành cảnh báo “cao/không cao”, mới sử dụng **TP, FP, FN, TN, Precision, Recall, F1**. Không phải một con số dự báo bất kỳ đều có Confusion Matrix sẵn.

## Ghi nhớ Chương 6

NFV/SFC giải bài toán bố trí chức năng và đường truyền. **AR, chi phí, độ trễ** đánh giá điều phối; **MAE** đánh giá dự báo tải; **Precision/Recall** đánh giá cảnh báo tải cao. Ba nhóm chỉ số không thay thế nhau.
