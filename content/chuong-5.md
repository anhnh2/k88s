# Chương 5. Cloud, Edge, IoT và Digital Twin

## 1. Một số đo cảm biến đi qua những đâu?

Thiết bị **IoT** ghi nhiệt độ, thời điểm đo và mã thiết bị. **Gateway** thu thập và chuyển tiếp; **Edge** có thể xử lý gần nguồn dữ liệu; **Cloud** thuận tiện cho lưu trữ và phân tích tập trung. Chỗ đặt việc xử lý ảnh hưởng đến độ trễ, băng thông, năng lực tính toán, chi phí và khả năng hoạt động khi mất kết nối WAN.

Ví dụ hệ thống điều hòa ghi dữ liệu từ ba thiết bị AHU. Nếu một bản tin gửi lại sau khi chưa nhận ACK, Server cần phân biệt **dòng dữ liệu nhận được** và **sự kiện duy nhất**.

## 2. Dữ liệu IoT thiếu và trùng

Trong mô phỏng Chương 5, có **360 mẫu dự kiến** (3 AHU × 120 thời điểm). Server nhận **360 dòng**, nhưng có **3 bản ghi trùng**, còn **357 sự kiện duy nhất**. Thiết bị AHU-02 thiếu mẫu ở các thời điểm 15, 16 và 82.

Con số 360 dòng nhận được không chứng minh dữ liệu đầy đủ. Cần kiểm tra mã thiết bị, thời điểm hoặc số thứ tự để biết bản ghi nào trùng, thiếu hay sai thời điểm.

**Mẹo nhớ:** “Đếm số thư trong hộp thư” không cho biết có bao nhiêu tin nhắn khác nhau; một người gửi lại ba lần vẫn chỉ là một nội dung.

## 3. Digital Twin là gì?

**Digital Twin (bản sao số)** liên kết trạng thái và mô hình của một đối tượng với dữ liệu quan sát. Trong ví dụ giảng dạy, đối tượng là phòng điều hòa; mô hình vật lý dự báo nhiệt độ bước tiếp theo, còn ML học phần sai lệch có quy luật mà mô hình vật lý chưa mô tả hết.

$$\widehat T_{hybrid}=\widehat T_{physics}+\widehat e_{ML}$$

Ví dụ: dự báo vật lý 24,7°C, ML hiệu chỉnh +0,2°C thì dự báo kết hợp là 24,9°C. Nếu cảm biến báo 25,4°C, residual tuyệt đối là 0,5°C. Nếu ngưỡng cảnh báo đã xác lập là 0,22°C, chương trình phát cảnh báo.

**Không nên suy luận quá mức:** Residual tăng có thể do sensor lỗi, môi trường thay đổi, nhiễu đo hoặc mô hình chưa phù hợp; không đủ chứng cứ để kết luận có tấn công mạng.

## 4. Vì sao cần cả MAE và Confusion Matrix?

Trên dữ liệu mô phỏng của Ví dụ 5.3, MAE dự báo nhiệt độ ở phần kiểm thử bình thường giảm từ **0,2005°C** (mô hình vật lý) xuống **0,0711°C** (mô hình kết hợp).

Nhưng hệ thống còn dùng residual để cảnh báo lỗi cảm biến. Kết quả trên 360 bước Test (40 bước có lỗi được chèn, 320 bước bình thường):

| | Dự báo bình thường | Dự báo lỗi |
|---|---:|---:|
| Thực tế bình thường | TN = 318 | FP = 2 |
| Thực tế có lỗi | FN = 0 | TP = 40 |

$$\mathrm{Precision}=\frac{40}{40+2}\approx95.24\%$$

$$\mathrm{Recall}=\frac{40}{40+0}=100\%$$

$$\mathrm{F1}=\frac{2\times40}{2\times40+2+0}\approx97.56\%$$

**MAE** trả lời “dự báo nhiệt độ sai lệch trung bình bao nhiêu độ C?”; **Recall/F1** trả lời “cảnh báo lỗi tốt đến đâu?”. Không thay một nhóm metric bằng nhóm còn lại.

![MAE của hai phương án Digital Twin](assets/figures/digital_twin_mae.svg)

## 5. Edge–Cloud–Split: một mô hình tốt chưa chắc là hệ thống tốt nhất

Ví dụ 5.4 sử dụng 600 cửa sổ Test mô phỏng. Các chỉ số về độ trễ và payload được **giả định theo mô hình**; điểm F1 được tính từ dự báo ML.

| Phương án | F1 | Trễ trung bình | P95 | Byte gửi |
|---|---:|---:|---:|---:|
| Edge | 0,627 | 3,0 ms | 3 ms | 0 |
| Cloud | 0,851 | 53,0 ms | 53 ms | 720.000 |
| Split | 0,826 | 36,8 ms | 56 ms | 24.512 |

Split giảm mạnh dữ liệu gửi đi và trễ trung bình so với Cloud, nhưng P95 ở ví dụ này lại **cao hơn** Cloud (56 so với 53 ms). Đây là minh họa rằng tối ưu trung bình không bảo đảm tốt nhất ở phần đuôi độ trễ.

![So sánh F1, độ trễ mô phỏng của Edge, Cloud và Split](assets/figures/edge_cloud_split.svg)

## 6. Liên hệ nghề nghiệp

Ở nhà máy, phát hiện lỗi sensor có thể cần Recall cao để không bỏ sót hỏng hóc. Trong hệ thống giám sát điện năng tại nhà, FP quá nhiều khiến người dùng tắt thông báo. Trong nông nghiệp thông minh, mạng WAN yếu làm xử lý tại Edge có lợi. Những quyết định này dùng chung kiến thức ML nhưng **trọng số nghiệp vụ khác nhau**.

## 7. Từ ma trận nhầm lẫn đến quyết định kiểm tra thiết bị

Với **40 lỗi được chèn** và **320 bước bình thường** trong ví dụ Digital Twin:

$$\mathrm{FPR}=\frac{2}{318+2}=0.625\%$$

$$\mathrm{Specificity}=\frac{318}{318+2}=99.375\%$$

$$\mathrm{FNR}=\frac{0}{40+0}=0\%$$

**Vì sao dùng?** FPR cho biết tỷ lệ báo nhầm *trong số các bước thật sự bình thường*; còn Precision cho biết tỷ lệ cảnh báo đúng *trong số các cảnh báo đã phát*. **Kết quả nói gì?** Hai bước bình thường bị cảnh báo nhầm, còn không bỏ sót lỗi nào trong phép thử này. **Khi không nên dùng?** Không được lấy Recall 100% trên dữ liệu lỗi chèn để tuyên bố sẽ phát hiện 100% sự cố cảm biến thực tế.

**Ví dụ dễ nhớ:** Một chiếc tủ lạnh thông minh báo “cửa chưa đóng” khi người dùng chỉ mở vài giây. Nếu cảnh báo liên tục thì Precision trong trải nghiệm thực tế có thể bị ảnh hưởng, dù hệ thống rất nhạy. Muốn thiết kế thông báo tốt phải kiểm tra cả FP, FN, thời gian trễ và thói quen người dùng.

> **Phân biệt:** MAE giảm nghĩa là dự báo nhiệt độ bình thường chính xác hơn trên tập kiểm thử đã chọn. Điều đó không tự bảo đảm cảnh báo lỗi tốt; để đánh giá cảnh báo vẫn cần Confusion Matrix và dữ liệu có nhãn lỗi.

## Ví dụ đời thường: cảm biến “nhiệt tình” hơn cả bảo vệ

Một cảm biến kho lạnh liên tục gọi điện cho người trực vì **tưởng cửa đang mở**. Hôm đầu, 10 lần báo thì 9 lần là cửa vẫn đóng. Người trực sẽ thắc mắc **Precision** chứ không chỉ Recall. Ngược lại, khi cửa thật sự mở mà hệ thống bỏ sót, điều cần kiểm tra là **FN, Recall, FNR**.

Nếu hệ thống còn dự báo nhiệt độ, hai câu hỏi phải tách biệt:

- **MAE**: dự báo lệch nhiệt độ thực tế trung bình bao nhiêu độ C?
- **F1/Recall**: cảnh báo “cửa mở / nhiệt độ bất thường” có đúng và có bỏ sót không?

Không dùng F1 để kết luận mô hình dự báo nhiệt độ liên tục tốt hơn, cũng không dùng MAE một mình để kết luận bộ cảnh báo an toàn.

## Ghi nhớ Chương 5

**Telemetry** cần kiểm tra trùng/thiếu; **Digital Twin** kết hợp dữ liệu với mô hình; **MAE** đánh giá dự báo số, **Precision/Recall/F1** đánh giá cảnh báo; **F1 và P95** phải cùng được xem khi chọn Edge, Cloud hay Split.
