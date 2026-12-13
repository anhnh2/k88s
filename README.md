# Sổ tay Công nghệ và lập trình Internet – Website V3

**Bản V3 – 13/12/2026.** Website đọc lý thuyết trên điện thoại, gồm **7 chương và 1 sổ tay ML**, hoạt động tại một địa chỉ GitHub Pages duy nhất. Website bổ trợ, **không thay thế** giáo trình, slide hoặc notebook Google Colab.

## Những thay đổi chính so với V2

1. **Không còn khung/cột mục lục cố định** bên trái, kể cả trên desktop. Trang học nằm giữa màn hình, đọc theo một cột. Nút `☰` mở mục lục nổi, đóng là trả toàn bộ chiều ngang cho bài đọc. Thanh đầu trang có nút tìm kiếm và điều chỉnh cỡ chữ.
2. **Nội dung ML được mở rộng thành các câu chuyện có lời giải:** bốn ô TP/TN/FP/FN với chuyện bánh biến mất trong ký túc xá; Accuracy cao nhưng bỏ sót gian lận; Precision cao nhưng Recall thấp; Recall cao nhưng báo oan; hai mô hình cùng F1 nhưng hậu quả khác nhau; FPR khác FDR; cùng MAE nhưng RMSE khác; MAPE khi giá trị thật gần 0 hoặc bằng 0.
3. **Thêm đồ họa SVG gốc** `assets/figures/bon-o-banh-bien-mat.svg`. Hình này minh họa bốn ô bằng ví dụ tự xây dựng; không sao chép hình ảnh nguồn bên ngoài. Các phần giải thích ngay dưới hình được trình bày thành từng thẻ xếp dọc trên điện thoại, không buộc phải đọc chữ nhỏ trong hình.
4. **Bảy chương vẫn có đầy đủ**, có liên hệ lại những ví dụ ML khi học Internet, mạng, API, Digital Twin, NFV và vận hành. Các kiến thức nâng cao của sổ tay V2 không bị xóa.
5. **142 công thức SVG đã kiểm tra**, 8 hình đồ họa; website hoạt động offline khi dùng bản xem trước tự chứa, bản triển khai không cần CDN hay máy chủ Python.

## Cách xuất bản GitHub Pages

1. Tạo repository mới, ví dụ `internet-learning`, tại GitHub. Chỉ đưa nội dung đã được phép công bố lên trang public.
2. Giải nén **ZIP của bản V3**. Chọn và tải **toàn bộ các file, folder bên trong** lên thư mục gốc của repository. Tệp `index.html` phải nằm ở thư mục gốc, cùng cấp với `style.css`, `app.js` và thư mục `assets/`.
3. Vào `Settings → Pages → Build and deployment → Deploy from a branch`, chọn `main` và `/(root)`, rồi `Save`.
4. Website có dạng `https://TEN-TAI-KHOAN.github.io/internet-learning/`. Nút chọn chương chỉ thay đổi phần `#home`, `#c1` ... `#c7`, `#ml` trong cùng một địa chỉ gốc.
5. Mở bằng điện thoại, thử nút `☰`, `Tìm`, tăng/giảm cỡ chữ, hình minh họa và các đường dẫn tra cứu ML.

**Lưu ý:** Chưa đăng lên tài khoản GitHub của người dùng; địa chỉ trên chỉ là ví dụ cú pháp.

## Cấu trúc nguồn

```
index.html                 # Trang duy nhất chứa 7 chương + sổ tay ML
style.css                  # Giao diện mobile-first, một cột
app.js                     # Chuyển chương, menu, tìm kiếm, cỡ chữ
content/                   # 9 tệp Markdown gốc (chủ động biên tập)
assets/figures/            # Các SVG biểu đồ và truyện bốn ô
assets/math/               # Các công thức đã kết xuất SVG
.nojekyll                  # Bảo đảm GitHub Pages phục vụ file tĩnh
requirements.txt
package.json
tools/build.py            # Dựng nội dung Markdown thành HTML
/tools/render_math.js      # Kết xuất LaTeX thành SVG tại lúc build
/tools/tao_bieu_do.py      # Tạo bảy đồ thị gốc
/tools/ve_truyen_banh.py    # Tạo hình minh họa bốn ô
/tools/test_v3.py          # Kiểm thử số học, tài nguyên và mobile
BAO_CAO_RA_SOAT_V3.md
```

## Cập nhật nội dung

**Để cập nhật bài học:** chỉnh tệp tương ứng trong `content/`, rồi dựng lại trang HTML. Sửa Markdown **không tự thay đổi** bản HTML đã dựng.

Cài công cụ dựng bản website (không cần cài trên máy người học):

```bash
python -m pip install -r requirements.txt
npm install
python tools/tao_bieu_do.py
python tools/ve_truyen_banh.py
python tools/build.py
```

Sau khi build, kiểm tra trước khi đăng:

```bash
python tools/kiem_tra_tinh_day_du.py
python tools/test_v3.py
```

## Quy ước học thuật

- Các tình huống bánh, cà phê, tin nhắn, gian lận, tủ đông, báo cháy... là **ví dụ giả định để minh họa toán học**; không phải dữ liệu thật từ bệnh viện, ngân hàng, người dùng hoặc công trình thực tế.
- Lớp dương cần được định nghĩa rõ trong mỗi phép tính. Precision, Recall, F1, FPR, FNR có các mẫu số khác nhau, không được dùng thay cho nhau.
- Không dùng riêng Accuracy khi lớp dương hiếm; không dùng riêng F1 để quyết định các yêu cầu an toàn; không dùng MAPE máy móc khi giá trị thực tế gần 0/bằng 0.
- Đồ họa bốn ô được vẽ mới bằng SVG để tương thích mobile, lấy cảm hứng từ cách giải thích trực quan Confusion Matrix mà giảng viên cung cấp. Không tái sử dụng ảnh có bản quyền của website khác.

## Giới hạn kiểm thử

Đã chạy trình duyệt Chromium tự động tại các kích thước 320, 360, 390, 768 và 1280 px trên một số trang đại diện; đã kiểm tra liên kết, công thức, ảnh, menu, tìm kiếm. **Chưa kiểm thử trực tiếp trên thiết bị iOS/Safari thật hoặc với nhóm học viên thật.** Cũng chưa công bố trên tài khoản GitHub cá nhân.
