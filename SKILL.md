---
name: ent-vsic-industry-codes
description: >-
  Kích hoạt khi: Doanh nghiệp muốn mở rộng hoạt động kinh doanh và cần bổ sung thêm mã ngành mới vào đăng ký kinh doanh. Hỗ trợ tra cứu mã ngành kinh tế cấp 4 theo Hệ thống ngành kinh tế Việt Nam (VSIC 2018), nhận diện ngành nghề kinh doanh có điều kiện và lập hồ sơ bổ sung, thay đổi ngành nghề doanh nghiệp. Đầu ra: Bảng ánh xạ mã ngành VSIC cấp 4 kèm mô tả chi tiết hợp lệ.
---

# Tra cứu và bổ sung mã ngành VSIC kinh doanh có điều kiện

> **Nhóm chuyên môn:** Pháp lý Doanh nghiệp & Đăng ký Kinh doanh | **Repository:** `vbc-official/ent-vsic-industry-codes`

## 1. Khi nào kích hoạt
- Doanh nghiệp muốn mở rộng hoạt động kinh doanh và cần bổ sung thêm mã ngành mới vào đăng ký kinh doanh.
- Cần xác định chính xác mã ngành cấp 4 và ghi chi tiết ngành nghề phù hợp với quy định pháp luật chuyên ngành.
- Cần kiểm tra xem ngành nghề dự kiến bổ sung có thuộc Danh mục ngành nghề đầu tư kinh doanh có điều kiện hoặc hạn chế tiếp cận thị trường đối với nhà đầu tư nước ngoài hay không.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Quyết định số 27/2018/QĐ-TTg của Thủ tướng Chính phủ ban hành Hệ thống ngành kinh tế Việt Nam.
- Luật Đầu tư số 61/2020/QH14 (Phụ lục IV - Danh mục ngành, nghề đầu tư kinh doanh có điều kiện) và các luật sửa đổi, bổ sung.
- Luật Doanh nghiệp số 59/2020/QH14 và Nghị định hướng dẫn về đăng ký doanh nghiệp hiện hành.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Mô tả hoạt động kinh doanh** | Mô tả cụ thể sản phẩm, dịch vụ hoặc mô hình kinh doanh thực tế doanh nghiệp dự định triển khai. |
| **Danh sách mã ngành hiện có** | Mã số doanh nghiệp hoặc danh mục ngành nghề hiện tại trên Cổng thông tin quốc gia. |
| **Cơ cấu sở hữu vốn** | Tỷ lệ vốn góp của nhà đầu tư nước ngoài (nếu có) để đối chiếu cam kết WTO và Nghị định 31/2021/NĐ-CP. |
| **Ngành nghề chính dự kiến** | Xác định có thay đổi ngành nghề kinh doanh chính hay chỉ bổ sung ngành phụ. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Ánh xạ hoạt động thực tế sang mã ngành VSIC cấp 4
  - Phân tách từng hoạt động kinh doanh thực tế và đối chiếu với bảng mã ngành cấp 4 tại Quyết định 27/2018/QĐ-TTg.
  - Viết phần 'Chi tiết' cho các mã ngành tổng hợp (ví dụ: bán buôn chuyên doanh khác, hoạt động dịch vụ hỗ trợ kinh doanh khác) đảm bảo không vi phạm ngành nghề cấm.

### Bước 2: Sàng lọc điều kiện kinh doanh và tỷ lệ sở hữu nước ngoài
  - Đối chiếu mã ngành với Phụ lục IV Luật Đầu tư để xác định yêu cầu về giấy phép con, chứng chỉ hành nghề hoặc vốn pháp định.
  - Nếu có vốn đầu tư nước ngoài, kiểm tra mã CPC tương ứng và điều kiện tiếp cận thị trường.

### Bước 3: Soạn thảo hồ sơ thông báo thay đổi ngành nghề
  - Lập Thông báo thay đổi nội dung đăng ký doanh nghiệp (mục bổ sung/sửa đổi ngành nghề).
  - Soạn Biên bản họp và Quyết định của Chủ sở hữu / Hội đồng thành viên / Đại hội đồng cổ đông.

### Bước 4: Nộp hồ sơ trực tuyến và nhận Giấy xác nhận
  - Nộp hồ sơ qua Cổng thông tin quốc gia về đăng ký doanh nghiệp.
  - Nhận Giấy xác nhận về việc thay đổi nội dung đăng ký doanh nghiệp (lưu ý ngành nghề không in trên Giấy chứng nhận ĐKDN mà cập nhật trên Cổng thông tin).

### Bước 5: Hoàn thiện điều kiện trước khi hoạt động thực tế
  - Lập danh sách giấy phép con hoặc chứng chỉ hành nghề bắt buộc phải xin trước khi xuất hóa đơn doanh thu cho ngành nghề mới.
  - Cập nhật mã ngành chính (nếu thay đổi) trên hệ thống thuế và thống kê.

## 5. Công thức & Quy tắc kiểm soát
- Nguyên tắc ghi mã ngành: Phải ghi theo mã ngành cấp 4 trong Hệ thống ngành kinh tế Việt Nam; đối với ngành nghề đầu tư kinh doanh có điều kiện chưa có trong hệ thống mã ngành thì ghi theo quy định tại văn bản quy phạm pháp luật chuyên ngành.
- Thời hạn thông báo thay đổi: Trong vòng 10 ngày kể từ ngày có quyết định thay đổi, bổ sung ngành nghề kinh doanh.
- Ngành nghề có điều kiện chỉ được phép kinh doanh thực tế kể từ khi đáp ứng đủ điều kiện và được cấp giấy phép con (nếu pháp luật chuyên ngành yêu cầu).

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Ghi mã ngành cấp 3 hoặc cấp 5 thay vì mã ngành cấp 4 theo Quyết định 27/2018/QĐ-TTg.
- [!] Bổ sung ngành nghề yêu cầu vốn pháp định (như kinh doanh bất động sản, lữ hành, bảo vệ, cho thuê lại lao động) nhưng vốn điều lệ công ty chưa đáp ứng hoặc không có chứng chỉ hành nghề.
- [!] Xuất hóa đơn cho dịch vụ mới trước khi đăng ký bổ sung mã ngành hoặc trước khi có giấy phép con.

### Checklist đầu ra bắt buộc
- [ ] Bảng ánh xạ mã ngành VSIC cấp 4 kèm mô tả chi tiết hợp lệ.
- [ ] Báo cáo rà soát ngành nghề kinh doanh có điều kiện và giấy phép con đi kèm.
- [ ] Bộ hồ sơ thông báo thay đổi ngành nghề (Thông báo, Quyết định, Biên bản họp).
- [ ] Giấy xác nhận thay đổi nội dung đăng ký doanh nghiệp (sau khi nộp).
