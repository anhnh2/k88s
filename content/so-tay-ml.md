# Sổ tay Machine Learning: hiểu bản chất, nhớ công thức, đọc đúng kết quả

Trang này là **bảng tra cứu chung** cho cả bảy chương. Các chỉ số được nhóm theo mục tiêu: phân loại, hồi quy, dự báo xác suất, phân cụm, đánh giá thời gian và quyết định vận hành. Không cần thuộc tất cả ngay. Hãy bắt đầu bằng **TP/TN/FP/FN, Accuracy, Precision, Recall, F1 và MAE**; khi cần, mở rộng sang các chỉ số còn lại.

> **Câu hỏi đầu tiên trước mọi công thức:** Mô hình đang dự báo **nhãn**, **con số**, **xác suất**, **nhóm** hay **chuỗi thời gian**? Chọn sai nhóm chỉ số thì kết quả có nhiều chữ số thập phân đến đâu cũng không nói đúng điều cần biết.

## Cách tra cứu trong vài phút

| Bạn đang muốn trả lời... | Hãy đọc những chỉ số này | Đừng nhầm với... |
|---|---|---|
| “Hệ thống có báo nhầm nhiều không?” | FP, Precision, FDR, FPR | FPR **khác** tỷ lệ báo nhầm trong số cảnh báo |
| “Có bỏ sót các sự cố thật không?” | FN, Recall, FNR | Accuracy cao chưa chắc tìm được sự cố |
| “Dự báo một con số lệch bao nhiêu?” | MAE, RMSE, Bias | F1 không dùng cho dự báo nhiệt độ liên tục |
| “Điểm xác suất có đáng tin không?” | Brier, Log Loss, Calibration | F1 không đánh giá mức tự tin của xác suất |
| “Xếp hạng nguy cơ tốt trên nhiều ngưỡng không?” | ROC-AUC, AP, PR curve | AUC không tự chọn ngưỡng cảnh báo |
| “Hệ thống có đáp ứng người dùng không?” | P95, SLI, Burn Rate | Đây không phải thước đo dự báo đúng của ML |

**Cách đọc mỗi ví dụ:** xác định *lớp dương hoặc đơn vị*, tính *tử số/mẫu số*, diễn giải bằng lời, rồi xem *khi nào chỉ số đó có thể gây hiểu nhầm*. Các ví dụ đời sống nhằm hỗ trợ ghi nhớ; nhãn được xác định từ hành vi quan sát được, không suy đoán tính cách hay ý định con người.

## A. Bốn ô nền tảng: Confusion Matrix

Quy ước **lớp 1 = có sự cố**, lớp 0 = không có sự cố. Đây là quy ước phải xác định trước mỗi phép tính.

| Nhãn thật \ Dự đoán | Bình thường (0) | Có sự cố (1) |
|---|---:|---:|
| Bình thường (0) | **TN = 60** | **FP = 10** |
| Có sự cố (1) | **FN = 6** | **TP = 24** |

**TP — True Positive:** 24 sự cố được báo đúng. **TN — True Negative:** 60 trường hợp bình thường được nhận đúng. **FP — False Positive:** 10 cảnh báo nhầm. **FN — False Negative:** 6 trường hợp bị bỏ sót.

**Mẹo nhớ không cần học vẹt:** Chữ **T/F** hỏi *dự đoán đúng hay sai?*; chữ **P/N** hỏi *mô hình dự báo có/không?*. Vì vậy **FP** là mô hình nói “có” nhưng thực tế “không”; **FN** là mô hình nói “không” nhưng thực tế “có”.

![Ma trận nhầm lẫn minh họa bằng 100 phiên](assets/figures/confusion_matrix.svg)

### Truyện bốn ô: “Ai đã ăn mất chiếc bánh?”

Hãy tưởng tượng sinh viên thiết kế **camera phát hiện bánh trong tủ lạnh biến mất** ở một ký túc xá. Hệ thống chỉ cần trả lời **“có mất bánh” (1)** hoặc **“không mất bánh” (0)**. Để biết nó nói đúng hay không, phải xem lại ảnh/tình huống thật. Đây là câu chuyện vui giả định, không phải dữ liệu thực nghiệm.

![Bốn tình huống phát hiện bánh biến mất: TP, FP, FN, TN](assets/figures/bon-o-banh-bien-mat.svg)

<div class="story-grid" aria-label="Bốn ô của ma trận nhầm lẫn trong tình huống bánh biến mất">
  <div class="story-card"><span class="story-key">TP · Báo đúng</span><p><strong>“Bánh biến mất thật!”</strong> Camera báo mất bánh. Bạn kiểm tra: chiếc bánh đã không còn. Chuông reo có ích.</p></div>
  <div class="story-card"><span class="story-key">FP · Báo oan</span><p><strong>“Bánh chỉ nấp sau hộp sữa.”</strong> Camera hét “mất bánh!”, cả phòng chạy tới, hóa ra bánh còn nguyên. Báo nhầm khiến mọi người mất công.</p></div>
  <div class="story-card"><span class="story-key">FN · Bỏ sót</span><p><strong>“Bánh mất, camera vẫn im.”</strong> Đây mới là nỗi buồn của chủ bánh: hệ thống không hề phát cảnh báo khi sự cố đã xảy ra.</p></div>
  <div class="story-card"><span class="story-key">TN · Bình yên</span><p><strong>“Bánh vẫn ở đó, không ai bị gọi dậy.”</strong> Camera không báo động; thực tế cũng không có mất bánh.</p></div>
</div>

**Hỏi nhanh:** Thay “mất bánh” bằng “gian lận ngân hàng”, “máy quá nhiệt” hoặc “email spam”, các chữ TP/FP/FN/TN có đổi cách tính không? **Không.** Chỉ đổi ý nghĩa **lớp dương (1)** và hậu quả của cảnh báo nhầm/bỏ sót.

**Bẫy thường gặp:** Trong từ “False Positive”, chữ *Positive* không có nghĩa “tình huống thật sự tích cực” hoặc “dương tính tốt”. Nó chỉ nói rằng **hệ thống đã dự đoán lớp dương**. Chữ *False* mới cho biết dự đoán đó sai.

#### Một ma trận, bốn câu hỏi để nhớ lâu

- **TP/TN:** Hệ thống nói đúng ở lớp dương và lớp âm bao nhiêu lần?
- **FP:** Trong bao nhiêu trường hợp hệ thống làm ầm lên **khi không có chuyện gì**?
- **FN:** Bao nhiêu lần **có chuyện thật** nhưng hệ thống không báo?
- **Đổi lớp dương:** Nếu tự nhiên chuyển nhãn 1 từ “có sự cố” sang “bình thường”, các ô sẽ đổi vai trò. Vì vậy **luôn ghi định nghĩa nhãn 1 trước khi tính**.

> **Nhớ bằng một câu:** *TP: có chuyện và có báo; FP: không chuyện mà có báo; FN: có chuyện mà không báo; TN: không chuyện, không báo.*

## B. Sáu chỉ số phân loại quan trọng nhất

### 1. Accuracy — Tỷ lệ dự đoán đúng chung

$$\mathrm{Accuracy}=\frac{TP+TN}{TP+TN+FP+FN}$$

Ví dụ trên: $84/100=84\%$. **Vì sao dùng?** Để biết tỷ lệ đúng chung khi cả hai lớp đều cần được tính. **Kết quả nói gì?** Trong 100 phiên, 84 phiên được nhận đúng. **Khi không nên dùng riêng?** Khi sự cố hiếm hoặc chi phí sai lệch giữa các lớp lớn: Accuracy có thể cao ngay cả khi bỏ sót hết sự cố.

#### Chuyện Accuracy: “Máy dự báo gian lận đạt 99% — nhưng không bắt được ai!”

Một cửa hàng thanh toán trực tuyến xử lý **1.000 đơn**, chỉ **10 đơn gian lận**. Người quản lý nhận báo cáo “Accuracy **99%**” và định thưởng cho mô hình. Nhưng khi mở ma trận nhầm lẫn, hệ thống hóa ra chỉ nói **“hợp lệ” với tất cả 1.000 đơn**: TN=990, FN=10, TP=0, FP=0. Không ai bị báo oan, nhưng **cả 10 giao dịch gian lận đều lọt**.

**Vì sao dùng Accuracy?** Nó hợp với tình huống muốn đo đúng/sai chung. **Kết quả 99% thực sự nói gì?** 990/1.000 dự đoán đúng, phần lớn nhờ lớp hợp lệ rất đông. **Khi không nên dùng một mình?** Khi lớp cần tìm hiếm hoặc giá của FN lớn. Lúc ấy hãy hỏi Recall, số FN và chi phí mất mát trước khi nhìn Accuracy.

<details class="story"><summary>Chuyện vui: bảng thành tích của “thầy bói dự báo trời không mưa”</summary><p>Cả tháng trời chỉ có một ngày mưa. Một người luôn nói “hôm nay không mưa” có thể đúng phần lớn ngày; nhưng đúng hôm bạn phơi chăn, người đó lại đoán sai. Accuracy giúp chấm cả tháng, còn người phơi chăn cần biết <strong>ngày mưa có bị bỏ sót không</strong>.</p></details>

### 2. Precision — Độ chính xác của các cảnh báo

$$\mathrm{Precision}=\frac{TP}{TP+FP}$$

Ví dụ: $24/34\approx70.6\%$. **Vì sao dùng?** Để biết những cảnh báo đã phát có đáng tin không. **Kết quả nói gì?** Cứ 34 lần báo sự cố thì 24 lần là đúng, 10 lần báo nhầm. **Khi không nên dùng riêng?** Nếu mô hình hiếm khi phát cảnh báo, Precision có thể đẹp dù bỏ sót gần hết sự cố: phải xem Recall và số FN.

#### Chuyện Precision: “Trợ lý cảnh báo khẩn — càng ít báo càng oai?”

Giả sử trong 100 ca trực có **30 ca cần kiểm tra** và 70 ca bình thường. Hệ thống A chỉ báo **một ca**, và may mắn báo đúng: TP=1, FP=0, FN=29. Khi đó **Precision = 100%** nhưng **Recall ≈ 3,3%**. Một bảng quảng cáo “không báo nhầm lần nào” có thể rất hấp dẫn, nhưng 29/30 ca cần chú ý đã bị bỏ qua.

Ngược lại, hệ thống B báo **cả 100 ca**: TP=30, FP=70, FN=0. Recall = 100%, nhưng Precision = 30%. Hệ thống B khiến người trực phải kiểm tra 70 ca bình thường. Một chỉ số đẹp ở mỗi phía đều có thể che giấu điểm yếu nghiêm trọng.

| Chiến lược | Precision | Recall | Vấn đề thật sự |
|---|---:|---:|---|
| Báo cực ít, chỉ một ca đúng | 100% | 3,3% | Bỏ sót 29 ca cần kiểm tra |
| Báo tất cả 100 ca | 30% | 100% | 70 cảnh báo nhầm |

**Mẹo:** Precision là chất lượng **của lời mình đã nói ra**; Recall là mức độ **nhớ gọi tên những việc thực sự xảy ra**.

### 3. Recall / Sensitivity / TPR — Tỷ lệ phát hiện sự cố thật

$$\mathrm{Recall}=\mathrm{TPR}=\frac{TP}{TP+FN}$$

Ví dụ: $24/30=80\%$. **Vì sao dùng?** Để biết có tìm được phần lớn sự cố thật không. **Kết quả nói gì?** Có 30 sự cố thật, tìm được 24, bỏ sót 6. **Khi không nên dùng riêng?** Nếu báo động sai làm gián đoạn lớn, mô hình cảnh báo gần như tất cả có Recall cao nhưng gây quá nhiều FP; cần xem Precision và quy trình xác minh.

#### Chuyện Recall: máy dò khói và chiếc bánh mì cháy

Trong một tòa nhà, điều đáng sợ là **có cháy thật nhưng chuông không kêu** — đó là **FN**. Vì thế ta rất quan tâm Recall của cảnh báo cháy. Tuy nhiên, nếu chuông cứ kêu khi ai đó nướng bánh mì, cả tòa nhà phải sơ tán liên tục: **FP cũng có hậu quả**.

- **Recall 90%** có nghĩa tìm được 90% trong *những sự kiện cháy thật đã có nhãn kiểm chứng*; không có nghĩa 90% mọi lần chuông kêu là đúng.
- **Precision 90%** có nghĩa trong *những lần chuông báo*, 90% là cháy thật; không có nghĩa hệ thống phát hiện được 90% số vụ cháy.
- Trong ứng dụng an toàn, mục tiêu phải dựa trên quy định và đánh giá rủi ro; không suy ra một ngưỡng vận hành chỉ từ câu chuyện này.

<details class="story"><summary>Ví dụ đời thường: bộ lọc lời mời đi cà phê</summary><p>Ta chỉ gắn nhãn <strong>“đã gửi lời mời có thời gian/địa điểm cụ thể”</strong>, không gắn nhãn “ai có tình cảm với ai”. Bộ lọc báo tất cả câu “để hôm nào” là lời mời sẽ có Recall cao nếu bắt cả lời mời thật, nhưng Precision thấp vì nhiều câu chỉ là lịch sự. Một lời hẹn thật bị bỏ sót là FN theo <em>quy ước nhãn hành vi</em>, không chứng minh được cảm xúc của bất kỳ người nào.</p></details>

### 4. F1-score — Cân bằng Precision và Recall

$$\mathrm{F1}=\frac{2PR}{P+R}=\frac{2TP}{2TP+FP+FN}$$

Với $P$ là Precision và $R$ là Recall: $F1=48/64=75\%$. **Vì sao dùng?** Khi cần một chỉ số tóm tắt đồng thời Precision và Recall. **Kết quả nói gì?** Đây là trung bình điều hòa, không phải tỷ lệ dự báo đúng chung. **Khi không nên dùng riêng?** F1 **không tính trực tiếp TN**, không phản ánh xác suất, chi phí FP/FN hay các mục tiêu độ trễ; vì vậy vẫn cần xem Confusion Matrix.

#### Chuyện F1: hai bộ cảnh báo có “điểm tổng kết” bằng nhau

Cùng một tập **140 phiên**, trong đó **40 phiên lỗi thật**, 100 phiên bình thường. Hai bộ cảnh báo có kết quả:

| Bộ cảnh báo | TP | FP | FN | TN | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| **A: ít báo oan** | 20 | 5 | 20 | 95 | 80% | 50% | 61,5% |
| **B: tìm nhiều lỗi hơn** | 32 | 32 | 8 | 68 | 50% | 80% | 61,5% |

Hai bộ có **cùng F1 ≈ 61,5%**. Nhưng nếu một lỗi bị bỏ sót khiến dây chuyền dừng, B phát hiện được thêm 12 lỗi. Ngược lại, nếu mỗi cảnh báo nhầm dẫn tới ngừng máy để kiểm tra, A chỉ tạo 5 cảnh báo nhầm thay vì 32.

**Vì sao F1 bằng nhau?** Trung bình điều hòa của (80%, 50%) bằng của (50%, 80%). **Không nên kết luận hai hệ thống tương đương về vận hành** chỉ vì có chung F1. Hãy mở ma trận nhầm lẫn và hỏi cái giá của FP và FN.

**Câu ghi nhớ:** *F1 là một câu tóm tắt, không phải toàn bộ câu chuyện.*

### 5. Specificity / TNR — Nhận đúng người bình thường

$$\mathrm{Specificity}=\mathrm{TNR}=\frac{TN}{TN+FP}$$

Ví dụ: $60/70\approx85.7\%$. **Vì sao dùng?** Để xem hệ thống có nhận đúng các trường hợp *không có sự cố* không. **Kết quả nói gì?** Trong 70 trường hợp bình thường, hệ thống nhận đúng 60. **Khi không nên dùng riêng?** Specificity cao không bảo đảm phát hiện được các trường hợp có sự cố; phải đọc cùng Recall.

#### Chuyện Specificity: bảo vệ cửa ra vào đừng làm khó người vô tội

Giả sử có **10.000 lượt vào cửa hợp lệ** trong một tháng. Một hệ thống có **FPR = 1%** đối với nhóm hợp lệ vẫn có thể chặn nhầm khoảng **100 lượt**, khiến nhân viên phải giải trình và đội bảo vệ tốn công xác minh. Khi ấy **Specificity = 99%** nghe rất cao, nhưng số FP tuyệt đối vẫn đáng quan tâm.

Hãy nhớ: Specificity tính trong **người/sự kiện âm thật**. Nó không nói hệ thống phát hiện được bao nhiêu vụ xâm nhập thật. Một hệ thống luôn cho qua tất cả có thể đạt Specificity 100% nhưng Recall của xâm nhập bằng 0%.

### 6. Balanced Accuracy — Quan tâm cả hai lớp

$$\mathrm{Balanced\ Accuracy}=\frac{\mathrm{Recall}+\mathrm{Specificity}}{2}$$

Ví dụ: $(0.8+0.85714)/2\approx82.86\%$. **Vì sao dùng?** Để cho hai lớp trọng số ngang nhau khi tóm tắt Recall và Specificity. **Kết quả nói gì?** Mức trung bình phát hiện đúng của hai lớp xấp xỉ 82,86%. **Khi không nên dùng riêng?** Nếu chi phí bỏ sót lớp dương cao hơn rất nhiều, việc cho hai lớp trọng số bằng nhau không phản ánh đầy đủ mục tiêu nghiệp vụ.

## C. Những tỷ lệ dễ nhầm khi đọc cảnh báo

### FPR — False Positive Rate

$$\mathrm{FPR}=\frac{FP}{FP+TN}=1-\mathrm{Specificity}$$

Ví dụ: $10/70\approx14.3\%$. **Mẫu số là tổng trường hợp bình thường thật**, chứ không phải tổng số cảnh báo. FPR **khác** $1-\mathrm{Precision}$.

#### FPR không phải “bao nhiêu phần trăm cảnh báo là sai”

Có **1.000 lượt giao dịch**, gồm **10 gian lận thật** và **990 hợp lệ**. Hệ thống phát hiện **9 gian lận** (TP=9, FN=1), nhưng báo nhầm **50 giao dịch hợp lệ** (FP=50, TN=940).

- **FPR** $=50/990\approx5,05\%$: khoảng 5% các giao dịch **hợp lệ thật** bị báo nhầm.
- **FDR** $=50/(9+50)\approx84,75\%$: trong những giao dịch **đã bị cảnh báo**, gần 85% là báo nhầm.
- **Precision** $=9/59\approx15,25\%$: trong 59 cảnh báo, chỉ 9 cảnh báo đúng.

Đây là lý do **một FPR có vẻ nhỏ vẫn có thể dẫn đến nhiều cảnh báo nhầm**, đặc biệt khi gian lận hiếm. Không nên báo cáo “FPR 5% nên cảnh báo đáng tin 95%”. Hai phần trăm đó dùng mẫu số khác nhau.

### FNR — False Negative Rate

$$\mathrm{FNR}=\frac{FN}{FN+TP}=1-\mathrm{Recall}$$

Ví dụ: $6/30=20\%$. Đây là tỷ lệ bỏ sót trên những sự cố có thật.

### NPV — Negative Predictive Value

$$\mathrm{NPV}=\frac{TN}{TN+FN}$$

Ví dụ: $60/66\approx90.9\%$. Khi hệ thống nói “bình thường”, có bao nhiêu trường hợp thực sự bình thường?

### FDR — False Discovery Rate

$$\mathrm{FDR}=\frac{FP}{TP+FP}=1-\mathrm{Precision}$$

Trong ví dụ $10/34\approx29.4\%$ các cảnh báo là cảnh báo nhầm. **FDR không phải FPR**: một bên chia cho **số cảnh báo**, bên kia chia cho **số trường hợp âm thật**.

### FOR — False Omission Rate

$$\mathrm{FOR}=\frac{FN}{TN+FN}=1-\mathrm{NPV}$$

Ví dụ $6/66\approx9.1\%$: trong những dự báo “bình thường”, bao nhiêu trường hợp thực tế có sự cố?

> **Bảng nhớ nhanh:** Precision — xét **những gì đã báo**; Recall — xét **những sự cố thật**; Specificity — xét **những trường hợp bình thường thật**; NPV — xét **những gì đã dự báo bình thường**.

### Cùng một số FP, tại sao FPR và FDR khác nhau?

Với bảng 100 phiên ban đầu có $FP=10$, $TN=60$, $TP=24$: FPR $=10/(10+60)=14.3\%$, còn FDR $=10/(10+24)=29.4\%$.

**Vì sao?** Hai phép tính lấy **mẫu số khác nhau**. FPR hỏi “trong 70 trường hợp *bình thường thật*, mấy trường hợp bị báo nhầm?”; FDR hỏi “trong 34 lần *đã cảnh báo*, mấy lần sai?”. Vì vậy không thể dùng FPR thay Precision hoặc FDR khi người vận hành muốn biết bao nhiêu cảnh báo gây mất công kiểm tra.

> **Chú ý:** Nếu một mẫu số bằng 0, tỷ lệ tương ứng không xác định theo phép chia thông thường. Khi thư viện trả 0 hoặc một giá trị khác theo quy ước, phải ghi chú cách xử lý.

## D. Khi hai lớp có tần suất rất khác nhau

**Prevalence (tỷ lệ lớp dương thực tế):**

$$\mathrm{Prevalence}=\frac{TP+FN}{TP+TN+FP+FN}$$

**Prediction positive rate (tỷ lệ dự báo dương):**

$$\mathrm{PPR}=\frac{TP+FP}{TP+TN+FP+FN}$$

Giả sử có **1.000 giao dịch**, trong đó **50 gian lận**. Một mô hình luôn nói “không gian lận” có Accuracy 95% nhưng Recall 0%. Nếu không có một dự báo dương nào, Precision là **không xác định về mặt toán học** vì mẫu số bằng 0; một số thư viện cho phép đặt quy ước trả 0 và cần nói rõ quy ước đó.

**Ví dụ y tế giả định:** Trong 1.000 trường hợp, có 20 trường hợp cần kiểm tra thêm. Mô hình tìm được 18 nhưng báo nhầm 98 người bình thường. Recall $18/20=90\%$, nhưng Precision $18/116\approx15.5\%$. Tỷ lệ tìm được cao không đồng nghĩa hầu hết cảnh báo đều đúng. Đây chỉ là ví dụ số học, không phải hướng dẫn sử dụng mô hình trong chẩn đoán.

### Ví dụ định lượng: cùng Accuracy, khác rủi ro

Trong một trung tâm dữ liệu có **20 khoảng quá tải** và **80 khoảng bình thường**, hai bộ cảnh báo đều dự báo đúng 90/100 khoảng:

| Bộ cảnh báo | TP | FP | FN | TN | Accuracy | Recall |
|---|---:|---:|---:|---:|---:|---:|
| A | 18 | 8 | 2 | 72 | 90% | 90% |
| B | 10 | 0 | 10 | 80 | 90% | 50% |

**Kết luận dùng được:** A bỏ sót ít hơn nhưng có nhiều cảnh báo nhầm hơn. **Kết luận không nên đưa ra:** “Hai mô hình tốt như nhau vì cùng Accuracy 90%”. Khi chi phí của một lần bỏ sót lớn, Recall và FN có thể quan trọng hơn Accuracy; nếu việc cảnh báo gây hành động không thể đảo ngược, phải cân nhắc thêm Precision và cơ chế xác minh.

## E. F-beta, MCC và thước đo mở rộng

### F-beta: chọn mức quan trọng của Recall

$$F_{\beta}=\frac{(1+\beta^2)PR}{\beta^2P+R}$$

$\beta=1$ là F1; $\beta>1$ nhấn mạnh Recall; $\beta<1$ nhấn mạnh Precision. Với ví dụ 100 phiên, $F_2=120/154\approx77.9\%$. Không nên chọn $\beta$ để khiến con số đẹp hơn; phải xuất phát từ hậu quả cảnh báo nhầm và bỏ sót.

### MCC — Matthews Correlation Coefficient

$$\mathrm{MCC}=\frac{TP\cdot TN-FP\cdot FN}{\sqrt{(TP+FP)(TP+FN)(TN+FP)(TN+FN)}}$$

MCC xét cả bốn ô; giá trị thường trong $[-1,1]$ khi xác định. Gần 1 thể hiện tương quan tốt; gần 0 là rất yếu; âm cho thấy tương quan ngược. Ví dụ 100 phiên có MCC xấp xỉ 0,636. Cần quy ước rõ khi mẫu số bằng 0.

### Cohen's Kappa — So với mức đồng thuận tình cờ

$$\kappa=\frac{p_o-p_e}{1-p_e}$$

$p_o$ là tỷ lệ đồng thuận quan sát được; $p_e$ là tỷ lệ đồng thuận kỳ vọng từ phân bố nhãn dự đoán và nhãn thật. Kappa hữu ích trong một số bài toán đánh giá nhãn, nhưng khó giải thích hơn Precision/Recall; không cần ưu tiên học thuộc khi mới bắt đầu.

### Macro, Micro và Weighted Average

Khi có nhiều lớp (ví dụ bình thường, cảnh báo nhẹ, cảnh báo nghiêm trọng), tính Precision/Recall/F1 riêng cho từng lớp theo cách **one-vs-rest**.

- **Macro:** trung bình các lớp với trọng số ngang nhau.
- **Weighted:** trung bình có trọng số theo số mẫu thật của từng lớp.
- **Micro:** cộng TP/FP/FN giữa các lớp trước rồi mới tính chỉ số.

Trong phân loại đơn nhãn đa lớp đầy đủ, micro-Precision, micro-Recall, micro-F1 bằng Accuracy. Nhưng điều này **không mặc nhiên đúng** cho mọi bài toán nhiều nhãn hoặc cách chọn tập lớp.

## F. ROC-AUC và PR-AUC: đánh giá qua nhiều ngưỡng

**ROC curve** biểu diễn TPR so với FPR khi thay ngưỡng. **ROC-AUC** tóm tắt khả năng xếp hạng trường hợp dương trước âm trên nhiều ngưỡng; với giả định thông thường và không có trường hợp ngoại lệ, AUC 0,5 tương ứng khả năng phân biệt ngẫu nhiên.

**Precision–Recall curve** biểu diễn Precision so với Recall. **Average Precision (AP)** tóm tắt đường PR theo một quy ước tính cụ thể; **AP không luôn bằng diện tích PR-AUC nội suy hình thang**.

Với sự cố cực hiếm, PR curve/AP thường cho góc nhìn hữu ích về hiệu quả phát cảnh báo. Không nên kết luận mô hình hoạt động tốt chỉ vì ROC-AUC cao nếu Precision ở mức cảnh báo cần dùng vẫn thấp.

> **Ví dụ thư rác:** Trong 9.900 thư bình thường, chỉ 1% bị báo nhầm tức là **99 thư**. Nếu hệ thống phát hiện đúng 90 thư rác và bỏ sót 10, Precision chỉ $90/(90+99)\approx47.6\%$. **FPR 1% vẫn có thể tạo ra rất nhiều cảnh báo nhầm khi lớp âm quá lớn.**

## G. Đánh giá xác suất: Calibration, Brier, Log Loss

**Brier Score:**

$$\mathrm{Brier}=\frac1n\sum_{i=1}^{n}(p_i-y_i)^2$$

Trong đó $p_i$ là xác suất lớp 1 do mô hình ước lượng, $y_i\in\{0,1\}$ là nhãn thật. Giá trị nhỏ tốt hơn trên cùng điều kiện.

**Binary Log Loss:**

$$\mathrm{LogLoss}=-\frac1n\sum_{i=1}^{n}\left[y_i\ln(p_i)+(1-y_i)\ln(1-p_i)\right]$$

Chỉ số này phạt nặng việc dự báo rất tự tin nhưng sai. Khi tính bằng máy cần tránh $\ln0$ thông qua cắt ngưỡng số học phù hợp.

**Calibration:** Nếu mô hình báo xác suất khoảng 0,8 cho 100 trường hợp tương tự, khoảng 80 trường hợp có nhãn 1 hay không? Một mô hình có ROC-AUC tốt vẫn có thể cần hiệu chuẩn xác suất. **ECE (Expected Calibration Error)** là một cách tổng hợp sai lệch hiệu chuẩn theo các nhóm xác suất; nó phụ thuộc cách chia nhóm, không phải kết luận cuối cùng duy nhất.

### Một ví dụ Brier tính bằng tay: F1 bằng nhau, xác suất không bằng nhau

Giữ ngưỡng 0,5 và nhãn thật của bốn trường hợp lần lượt là **1, 0, 1, 0**. Mô hình A dự báo xác suất lớp dương **0,90; 0,80; 0,60; 0,10**, mô hình B dự báo **0,70; 0,51; 0,80; 0,10**. Hai mô hình cho cùng nhãn 1, 1, 1, 0 nên đều có **F1 = 0,80**. Nhưng:

$$\mathrm{Brier}_A=0.205,\qquad \mathrm{Brier}_B\approx0.1000$$

**Vì sao dùng Brier?** Vì F1 chỉ xét nhãn sau ngưỡng, còn Brier còn quan tâm độ tự tin của dự báo xác suất. **Khi không nên dùng riêng Brier?** Khi cần bảo đảm phát hiện sự cố tại một ngưỡng cụ thể; phải đọc cả Recall, FP, FN và kiểm tra hiệu chuẩn trên dữ liệu đủ lớn. Bốn mẫu chỉ minh họa phép tính, không thể kết luận mô hình B luôn đáng tin hơn.

## H. Đánh giá hồi quy: dự báo con số

Cho $y_i$ là giá trị thực, $\widehat y_i$ là giá trị dự báo và $n$ là số mẫu.

### MAE — Mean Absolute Error

$$\mathrm{MAE}=\frac1n\sum_{i=1}^{n}|y_i-\widehat y_i|$$

Dễ giải thích, giữ nguyên đơn vị của đại lượng: °C, ms, Mbit/s, đồng...

#### Chuyện MAE: ứng dụng hứa “giao trong bao nhiêu phút?”

Một ứng dụng dự báo thời gian giao hàng trên **4 đơn**. Sai số tuyệt đối lần lượt là **2, 4, 6, 8 phút**. MAE $=(2+4+6+8)/4=5$ phút. Điều ấy có nghĩa: **trung bình mỗi lần dự báo lệch 5 phút về độ lớn**, không có nghĩa đơn nào cũng lệch đúng 5 phút; cũng không nói ứng dụng thường giao sớm hay muộn.

Nếu 4 sai số có dấu lần lượt là $-2,+4,-6,+8$ phút, sai số trung bình có dấu chỉ là $+1$ phút: con số nhỏ vì hai phía bù trừ. MAE vẫn bằng 5 phút. **MAE không cho biết hướng sai**, muốn biết xu hướng dự báo cao/thấp phải xem thêm Bias (sai số có dấu).

<details class="story"><summary>Chuyện vui: đồng hồ báo giờ người yêu “sắp đến”</summary><p>“Anh đến trong 5 phút” mà thực tế 20 phút sau mới tới là sai số 15 phút trong một lần. Nhưng chỉ từ một lần không thể ước lượng MAE ổn định. Muốn chấm mô hình phải có nhiều lần dự báo, cùng quy tắc đo và nhãn thực tế được ghi nhận.</p></details>

### MSE — Mean Squared Error

$$\mathrm{MSE}=\frac1n\sum_{i=1}^{n}(y_i-\widehat y_i)^2$$

Phạt mạnh sai số lớn hơn, đơn vị bị bình phương.

### RMSE — Root Mean Squared Error

$$\mathrm{RMSE}=\sqrt{\frac1n\sum_{i=1}^{n}(y_i-\widehat y_i)^2}$$

Cùng đơn vị với biến mục tiêu; nhạy với vài sai số lớn.

Ví dụ tải mạng thực **50, 70, 80** Mbit/s, dự báo **53, 65, 84**: MAE = 4 Mbit/s; MSE $=50/3\approx16.67$ (Mbit/s)²; RMSE $\approx4.08$ Mbit/s.

#### Chuyện RMSE: hai hệ thống cùng MAE nhưng cú sai “đau” khác nhau

Hai hệ thống điều khiển nhiệt độ đều có bốn sai số tuyệt đối:

- **A:** 4, 4, 4, 4 °C → MAE = 4°C, RMSE = 4°C.
- **B:** 0, 0, 0, 16 °C → MAE = 4°C, RMSE = 8°C.

$$\mathrm{RMSE}_B=\sqrt{\frac{0^2+0^2+0^2+16^2}{4}}=8\,^{\circ}\mathrm C$$

Nếu đây là phòng bảo quản nhiệt độ nhạy cảm, một lần sai 16°C có thể đáng ngại hơn bốn lần sai 4°C. **RMSE phạt lỗi lớn mạnh hơn MAE**, nhưng không có nghĩa cứ RMSE thấp nhất là đủ an toàn: phải xem sai số cực đại, thời điểm xuất hiện lỗi và yêu cầu ngành nghề.

### Bias / Mean Error — Sai lệch có hướng

$$\mathrm{ME}=\frac1n\sum_{i=1}^{n}(\widehat y_i-y_i)$$

Có thể gần 0 dù các sai số dương và âm lớn triệt tiêu nhau. Dùng cùng MAE/RMSE để phát hiện xu hướng dự báo thiếu hoặc dư.

### R² — Coefficient of Determination

$$R^2=1-\frac{\sum_i(y_i-\widehat y_i)^2}{\sum_i(y_i-\overline y)^2}$$

So với dự báo bằng trung bình $\overline y$ trên tập đánh giá. Có thể âm khi mô hình kém hơn baseline; khi phương sai nhãn bằng 0, cần quy ước xử lý riêng. R² **không phải** phần trăm mẫu dự báo đúng.

### MAPE — Mean Absolute Percentage Error

$$\mathrm{MAPE}=\frac{100\%}{n}\sum_{i=1}^{n}\left|\frac{y_i-\widehat y_i}{y_i}\right|$$

Dễ đọc dưới dạng %, nhưng không xác định nếu $y_i=0$, và không phù hợp với một số đại lượng có giá trị gần 0 hoặc thay đổi dấu.

#### Chuyện MAPE: “Sai có 10 đơn vị” mà thành 1.000%!

Một cửa hàng dự báo **11 cốc cà phê** nhưng ngày đó chỉ bán được **1 cốc**. Sai lệch tuyệt đối là 10 cốc; phần trăm sai lệch của riêng ngày ấy là $10/1\times100\%=1000\%$. Nếu thực tế **0 cốc**, công thức MAPE thông thường **không tính được** vì phải chia cho 0.

Đổi sang ví dụ dự báo **1.010 cốc** khi thực tế **1.000 cốc**: cùng sai số 10 cốc nhưng APE chỉ còn 1%. Vì vậy MAPE dễ bị những ngày có giá trị thực tế rất nhỏ chi phối và không phải lựa chọn tốt cho chuỗi nhiều số 0 hoặc gần 0.

| Thực tế | Dự báo | Sai số tuyệt đối | APE |
|---:|---:|---:|---:|
| 1 cốc | 11 cốc | 10 cốc | 1.000% |
| 1.000 cốc | 1.010 cốc | 10 cốc | 1% |
| 0 cốc | 10 cốc | 10 cốc | **Không xác định** |

**Mẹo nhớ:** *MAE hỏi “lệch bao nhiêu cốc”; MAPE hỏi “lệch bao nhiêu so với số cốc thực tế”; RMSE hỏi “có cú sai rất lớn không?”.*

### WAPE — Weighted Absolute Percentage Error

$$\mathrm{WAPE}=\frac{\sum_i|y_i-\widehat y_i|}{\sum_i|y_i|}\times100\%$$

Cần kiểm tra mẫu số có khác 0; có thể bị ảnh hưởng bởi mức tải của tập đánh giá. Không thay MAE trong mọi tình huống.

### sMAPE và MASE

**sMAPE** thường dùng tỷ lệ $2|y-\widehat y|/(|y|+|\widehat y|)$, nhưng có nhiều quy ước và cần định nghĩa cách xử lý mẫu số 0. **MASE** chia MAE cho sai số của baseline dự báo ngây thơ trên **tập Train**; phù hợp khi so chuỗi thời gian khác thang đo, nhưng phải nêu rõ chu kỳ và baseline.

**Median Absolute Error** dùng trung vị của sai số tuyệt đối, ít bị vài ngoại lệ rất lớn chi phối hơn MAE. **Pinball/Quantile Loss** hữu ích khi dự báo phân vị để chuẩn bị năng lực an toàn, thay vì chỉ dự báo trung bình.

### Cùng MAE, mức rủi ro khác nhau

Hai hệ thống đều có **MAE = 4°C** trên bốn mẫu, nhưng phân bố sai số rất khác:

| Mô hình | Bốn sai số tuyệt đối (°C) | MAE | Sai số lớn nhất |
|---|---|---:|---:|
| A | 4, 4, 4, 4 | 4°C | 4°C |
| B | 0, 0, 0, 16 | 4°C | 16°C |

**Vì sao dùng MAE?** Để diễn giải sai lệch tuyệt đối trung bình theo đơn vị gốc. **Kết quả nói gì?** Trung bình đều là 4°C. **Khi không nên dùng riêng?** Khi lỗi hiếm nhưng rất lớn có thể nguy hiểm hoặc tốn kém: cần xem RMSE, phân vị sai số, lỗi cực đại và yêu cầu an toàn. Không nên kết luận hai hệ thống có cùng mức rủi ro chỉ vì cùng MAE.

### Bảng so sánh ba thước đo bằng cùng một chuyện

| Câu hỏi của người quản lý | Thước đo gợi ý | Không được hiểu nhầm |
|---|---|---|
| Trung bình một chuyến giao hàng dự báo lệch mấy phút? | **MAE** | Không nói riêng các lần lệch cực lớn |
| Một vài chuyến trễ cực lớn có bị phạt mạnh không? | **RMSE** | Không phải sai số của một lần điển hình |
| Lệch bao nhiêu % so với thời gian thực tế? | **MAPE**, chỉ nếu mẫu số phù hợp | Không dùng máy móc khi thời gian thực tế bằng 0/gần 0 |

**Cùng kết quả số học chưa chắc cùng quyết định:** Dự báo nhiệt độ cho tủ đông có thể ưu tiên phát hiện lỗi cực đoan; dự báo lượng bán hàng có thể dùng MAE để lập kế hoạch; dự báo điện năng có mùa vụ có thể cần thêm MASE hoặc WAPE. Chỉ số phải phục vụ **quyết định**, không phải làm đẹp báo cáo.

## I. Đánh giá dự báo chuỗi thời gian

Dự báo tải mạng bước kế tiếp phải chỉ dùng dữ liệu có sẵn **trước bước đó**. Các đặc trưng `lag_1`, `lag_2` là giá trị đã quan sát ở các bước trước; không được đưa giá trị tương lai vào Feature. Nên chia Train → Validation → Test theo thời gian nếu mục tiêu là dự báo tương lai.

So sánh với **Persistence** (lấy giá trị gần nhất) trước khi kết luận mô hình phức tạp có ích. Chỉ số MAE thấp hơn không đồng nghĩa luôn cấp đủ tài nguyên, vì còn chính sách dự phòng, ngưỡng, thời điểm phản ứng và khả năng chịu lỗi.

## J. Phân cụm và phát hiện bất thường

**Inertia (K-means):** tổng bình phương khoảng cách từ điểm tới tâm cụm. Nó thường giảm khi số cụm tăng nên không nên chỉ xem nhỏ hơn là tốt hơn.

**Silhouette Score:** so độ gần của một điểm với cụm của mình và cụm gần nhất khác, giá trị thường trong $[-1,1]$ khi xác định. Gần 1 thường gợi ý phân cụm rõ hơn theo thước đo khoảng cách đã dùng.

**Davies–Bouldin Index:** đánh giá mức độ phân tán nội cụm và tách biệt liên cụm, nhỏ thường tốt hơn theo quy ước chỉ số. Các chỉ số cụm không chứng minh phân cụm có ý nghĩa nghiệp vụ.

Trong phát hiện bất thường không giám sát, nhãn thật có thể chưa sẵn; khi được kiểm chứng về sau mới tính TP/FP/FN/TN và Precision/Recall/F1. Việc có “điểm bất thường cao” không trực tiếp bằng xác suất gặp sự cố.

### Nhắc nhanh: chỉ số phân cụm không thay được nhãn thật

Một cửa hàng có thể nhóm hóa đơn thành ba cụm dựa trên giá trị mua hàng và số lần quay lại. Silhouette cao cho biết các điểm tách biệt tốt **theo đặc trưng/khoảng cách đã chọn**, không chứng minh có một nhóm “khách hàng tốt” hoặc “khách hàng xấu”. Muốn nói đến gian lận, cần định nghĩa sự kiện gian lận, có nhãn đáng tin cậy và đánh giá bằng chỉ số phù hợp.

## Bảng tra “khi nào KHÔNG dùng một mình?”

| Chỉ số | Khi nào dễ gây hiểu nhầm nếu dùng riêng? | Chỉ số nên xem kèm |
|---|---|---|
| Accuracy | Sự cố rất hiếm hoặc hậu quả FP/FN khác nhau | Confusion Matrix, Recall, Precision |
| Precision | Mô hình rất ít báo động nên bỏ sót nhiều | Recall, FN, Prevalence |
| Recall | Báo động quá nhiều gây lãng phí hoặc chặn nhầm | Precision, FP, chi phí |
| F1 | Cần đo khả năng nhận đúng lớp âm hoặc chất lượng xác suất | Specificity, FPR, Calibration |
| Specificity / FPR | Muốn biết tỷ lệ cảnh báo *đúng* trong số đã phát | Precision, FDR |
| ROC-AUC | Cần biết hiệu quả tại **một ngưỡng** hoặc lớp dương hiếm | PR curve/AP, Precision–Recall tại ngưỡng |
| Brier / Log Loss | Cần biết số sự cố bị bỏ sót khi phát cảnh báo | Recall, FN, F1 |
| MAE | Sai số hiếm nhưng cực lớn là vấn đề | RMSE, sai số cực đại, phân vị |
| R² | Muốn biết sai số thực tế theo °C, ms, Mbit/s | MAE, RMSE |
| Silhouette | Chưa có chứng cứ rằng cụm có ý nghĩa nghiệp vụ | Kiểm tra dữ liệu, chuyên gia lĩnh vực |
| SLI / P95 | Muốn đánh giá dự báo ML đúng hay sai | F1, MAE hoặc metric ML thích hợp |

## K. Metric ML và metric hệ thống: hai bảng điểm khác nhau

| Câu hỏi | Chỉ số phù hợp |
|---|---|
| Có phát hiện được gian lận không? | Recall, Precision, F1, FP, FN |
| Dự báo nhiệt độ sai bao nhiêu độ? | MAE, RMSE, Bias |
| Xác suất báo 80% có đáng tin không? | Calibration, Brier, Log Loss |
| Dịch vụ có phản hồi đúng hạn không? | SLI, P95, timeout |
| Thuật toán nhận được bao nhiêu yêu cầu? | Acceptance Ratio |
| Quyết định cấp phát có lãng phí không? | Thiếu, dư, chi phí, độ trễ |
| Hệ thống mới có nên mở rộng không? | Release Gate kết hợp chất lượng, hiệu năng, quyền |

**Đừng nhầm:** Acceptance Ratio 80% không có nghĩa Accuracy 80%; Burn Rate 2 không có nghĩa 2% lỗi; F1 0,9 không có nghĩa P95 tốt.

## L. Mười tình huống để nhớ lâu

| Tình huống | FP (báo nhầm) | FN (bỏ sót) | Gợi ý metric |
|---|---|---|---|
| Ngân hàng phát hiện gian lận | Khóa nhầm giao dịch hợp lệ | Bỏ sót giao dịch gian lận | Precision, Recall, chi phí |
| Nhà máy phát hiện máy lỗi | Bảo trì máy vẫn tốt | Máy lỗi không được kiểm tra | Recall, FNR, downtime |
| Bệnh viện sàng lọc giả định | Mời kiểm tra thêm người không mắc | Không nhận diện người cần kiểm tra | Recall, Precision, Specificity |
| Email lọc spam | Email quan trọng vào Spam | Spam lọt hộp thư | Precision, FPR |
| Nông trại dự báo thiếu nước | Tưới thừa | Cây thiếu nước | MAE và chi phí quyết định |
| Trường học cảnh báo nộp bài muộn | Nhắc nhầm bạn đã làm xong | Không nhắc bạn sắp trễ | Precision, Recall |
| Dịch vụ IoT báo sensor lỗi | Kỹ thuật viên kiểm tra nhầm | Sensor lỗi tiếp tục hoạt động | FP, FN, F1 |
| Ứng dụng an ninh phát hiện đăng nhập lạ | Khóa nhầm tài khoản | Cho phép đăng nhập rủi ro | FPR, Recall, rủi ro |
| Ứng dụng dự báo kẹt xe | Khuyên đi đường vòng không cần thiết | Báo thông thoáng khi đang tắc | MAE, FN theo ngưỡng |
| Ứng dụng hẹn hò *đùa vui* | Báo “có tín hiệu” khi người ta chỉ lịch sự | Không nhận ra lời mời hẹn thật | TP/FP/FN; không suy ra tình cảm thật |

### Ba tình huống tính nhẩm

**Quán cà phê:** Máy dự báo đơn bị pha sai. Trong 20 đơn bị pha sai, máy phát hiện 18; đồng thời báo nhầm 12 đơn đúng. Recall $18/20=90\%$, Precision $18/(18+12)=60\%$. Đừng khen máy 90% mà quên 12 người bị làm phiền.

**Ứng dụng hẹn hò (mang tính hài hước):** Bạn dự báo 10 người sẽ trả lời tin nhắn, nhưng chỉ 6 người trả lời; ngoài ra 2 người bạn không dự báo lại trả lời. Khi **“có trả lời” là lớp dương**, TP=6, FP=4, FN=2. Precision $6/10=60\%$, Recall $6/8=75\%$. Những phép tính này không chứng minh được ai “thích” ai: dữ liệu và nhãn đã định nghĩa rất hẹp.

**Văn phòng:** Một công cụ gắn cờ “cuộc họp đáng ra chỉ cần email”. 25 cuộc họp thực sự không cần thiết; công cụ phát hiện 20 và báo nhầm 5 cuộc họp hữu ích. Precision $20/25=80\%$, Recall $20/25=80\%$. Hai tỷ lệ vô tình bằng nhau nhưng **mẫu số có ý nghĩa khác nhau**.

## Mở nhanh: năm tình huống có lời giải

| Tình huống minh họa | Dữ liệu | Kết quả | Điều cần nhớ |
|---|---|---|---|
| Quầy thanh toán ngân hàng | 12 giao dịch gian lận thật; phát hiện 9, báo nhầm 3 | Recall $9/12=75\%$; Precision $9/(9+3)=75\%$ | Hai tỷ lệ bằng nhau ở ví dụ này, **mẫu số có ý nghĩa khác nhau** |
| Hệ thống kho lạnh | 40 lỗi thật; bỏ sót 4, báo nhầm 12 | Recall $36/40=90\%$; Precision $36/48=75\%$ | Độ nhạy cao chưa chắc ít báo nhầm |
| Nhà mạng dự báo băng thông | Thực tế 20, 30 Mbit/s; dự báo 25, 33 | MAE $(5+3)/2=4$ Mbit/s | Không phải Accuracy 4%; đây là **4 Mbit/s** |
| Lọc thư điện tử | 100 spam thật; tìm được 95, báo nhầm 190 thư thường | Recall 95%; Precision $95/285\approx33.3\%$ | Phần lớn cảnh báo có thể sai dù Recall cao |
| Tin nhắn hẹn hò (đùa vui) | Dự báo 10 người trả lời, có 6 người trả lời trong số đó và 2 người khác trả lời | Precision 60%; Recall 75% | “Trả lời” là nhãn quan sát được; không suy luận **tình cảm** |

Những con số trên là ví dụ số học để học và ôn lại, không phải số liệu đo từ tổ chức hoặc dịch vụ thật.

## M. Những bẫy cần nhớ trước khi báo cáo một kết quả

1. **Chưa quy ước lớp dương:** TP/FP/FN/TN có thể bị đảo nghĩa.
2. **Nhìn Accuracy khi lớp dương hiếm:** mô hình “luôn bình thường” có thể được điểm cao.
3. **Đổi ngưỡng trên Test:** kết quả đánh giá bị lạc quan; cần dùng Validation.
4. **Lẫn xác suất với nhãn:** F1 dùng nhãn sau ngưỡng, Brier dùng xác suất và nhãn thật.
5. **Không nói đơn vị:** MAE 5 có thể là 5 ms, 5°C, 5 Mbit/s — ý nghĩa rất khác.
6. **Bỏ qua FP và FN trong nghiệp vụ:** F1 tương đương vẫn có thể dẫn tới chi phí rất khác.
7. **Không xử lý mẫu số bằng 0:** một vài metric trở nên không xác định; ghi rõ quy ước.
8. **So các mô hình trên Test khác nhau:** kết luận không công bằng.
9. **Xem drift là bằng chứng mô hình hỏng:** cần nhãn thật và điều tra nguyên nhân.
10. **Xem kết quả giả lập như chứng minh triển khai:** phải thử trên hệ thống thực trước khi đưa ra cam kết.

## Kết luận: năm câu hỏi để tự giải thích mọi kết quả ML

**(1)** Mô hình dự báo gì? **(2)** Lớp dương hoặc đơn vị dự báo là gì? **(3)** Dữ liệu Train/Validation/Test đã tách phù hợp chưa? **(4)** Chỉ số nào phản ánh đúng hậu quả sai sót? **(5)** Kết quả có giúp đưa ra quyết định vận hành tốt hơn không?

Nếu trả lời được năm câu hỏi này, người học đã đi xa hơn việc chỉ thuộc công thức.
