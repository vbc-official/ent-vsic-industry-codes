# Tra cứu và bổ sung mã ngành VSIC kinh doanh có điều kiện

> **Nhóm chuyên môn:** Pháp lý Doanh nghiệp & Đăng ký Kinh doanh | **Kho độc lập:** `vbc-official/ent-vsic-industry-codes` | **Giấy phép:** MIT

Hỗ trợ tra cứu mã ngành kinh tế cấp 4 theo Hệ thống ngành kinh tế Việt Nam (VSIC 2018), nhận diện ngành nghề kinh doanh có điều kiện và lập hồ sơ bổ sung, thay đổi ngành nghề doanh nghiệp.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Tra cứu và bổ sung mã ngành VSIC kinh doanh có điều kiện** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp muốn mở rộng hoạt động kinh doanh và cần bổ sung thêm mã ngành mới vào đăng ký kinh doanh.
- Cần xác định chính xác mã ngành cấp 4 và ghi chi tiết ngành nghề phù hợp với quy định pháp luật chuyên ngành.
- Cần kiểm tra xem ngành nghề dự kiến bổ sung có thuộc Danh mục ngành nghề đầu tư kinh doanh có điều kiện hoặc hạn chế tiếp cận thị trường đối với nhà đầu tư nước ngoài hay không.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ent-vsic-industry-codes` để thực hiện: Tra cứu và bổ sung mã ngành VSIC kinh doanh có điều kiện."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Tra cứu và bổ sung mã ngành VSIC kinh doanh có điều kiện."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Tra cứu và bổ sung mã ngành VSIC kinh doanh có điều kiện."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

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


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Mô tả hoạt động kinh doanh** | Mô tả cụ thể sản phẩm, dịch vụ hoặc mô hình kinh doanh thực tế doanh nghiệp dự định triển khai. |
| **Danh sách mã ngành hiện có** | Mã số doanh nghiệp hoặc danh mục ngành nghề hiện tại trên Cổng thông tin quốc gia. |
| **Cơ cấu sở hữu vốn** | Tỷ lệ vốn góp của nhà đầu tư nước ngoài (nếu có) để đối chiếu cam kết WTO và Nghị định 31/2021/NĐ-CP. |
| **Ngành nghề chính dự kiến** | Xác định có thay đổi ngành nghề kinh doanh chính hay chỉ bổ sung ngành phụ. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Mô tả hoạt động kinh doanh": "<Mô tả cụ thể sản phẩm, dịch vụ hoặc mô hình kinh>",
  "Danh sách mã ngành hiện có": "<Mã số doanh nghiệp hoặc danh mục ngành nghề hiện>",
  "Cơ cấu sở hữu vốn": "<Tỷ lệ vốn góp của nhà đầu tư nước ngoài (nếu có)>",
  "Ngành nghề chính dự kiến": "<Xác định có thay đổi ngành nghề kinh doanh chính>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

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

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Nguyên tắc ghi mã ngành: Phải ghi theo mã ngành cấp 4 trong Hệ thống ngành kinh tế Việt Nam; đối với ngành nghề đầu tư kinh doanh có điều kiện chưa có trong hệ thống mã ngành thì ghi theo quy định tại văn bản quy phạm pháp luật chuyên ngành.
- Thời hạn thông báo thay đổi: Trong vòng 10 ngày kể từ ngày có quyết định thay đổi, bổ sung ngành nghề kinh doanh.
- Ngành nghề có điều kiện chỉ được phép kinh doanh thực tế kể từ khi đáp ứng đủ điều kiện và được cấp giấy phép con (nếu pháp luật chuyên ngành yêu cầu).

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Ghi mã ngành cấp 3 hoặc cấp 5 thay vì mã ngành cấp 4 theo Quyết định 27/2018/QĐ-TTg.
- [!] Bổ sung ngành nghề yêu cầu vốn pháp định (như kinh doanh bất động sản, lữ hành, bảo vệ, cho thuê lại lao động) nhưng vốn điều lệ công ty chưa đáp ứng hoặc không có chứng chỉ hành nghề.
- [!] Xuất hóa đơn cho dịch vụ mới trước khi đăng ký bổ sung mã ngành hoặc trước khi có giấy phép con.

### Checklist đầu ra bắt buộc
- [ ] Bảng ánh xạ mã ngành VSIC cấp 4 kèm mô tả chi tiết hợp lệ.
- [ ] Báo cáo rà soát ngành nghề kinh doanh có điều kiện và giấy phép con đi kèm.
- [ ] Bộ hồ sơ thông báo thay đổi ngành nghề (Thông báo, Quyết định, Biên bản họp).
- [ ] Giấy xác nhận thay đổi nội dung đăng ký doanh nghiệp (sau khi nộp).

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ent-vsic-industry-codes.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ent-vsic-industry-codes` (Windows) hoặc `~/.gemini/config/plugins/ent-vsic-industry-codes` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ent-vsic-industry-codes/` vào `.agents/skills/ent-vsic-industry-codes` hoặc `.claude/skills/ent-vsic-industry-codes`.

### Cấu trúc tệp trong Repository
```text
ent-vsic-industry-codes/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ent-vsic-industry-codes/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
