---
name: fnb-central-kitchen-commissary
description: >-
  Kích hoạt khi: Chuỗi F&B mở rộng từ 3 đến 5 cửa hàng trở lên và gặp khó khăn về đồng nhất hương vị giữa các chi nhánh. Lập kế hoạch thiết kế, tổ chức sản xuất, định giá chuyển giao nội bộ và điều phối logistics từ Bếp trung tâm (Central Kitchen / Commissary) đến các điểm bán lẻ trong chuỗi F&B nhằm chuẩn hóa chất lượng và tối ưu chi phí quy mô. Đầu ra: Bản mô tả mô hình vận hành Bếp trung tâm (Central Kitchen Operating Model) và sơ đồ phân luồng 1 chiều.
---

# Thiết kế vận hành Bếp trung tâm (Central Kitchen) cấp hàng cho chuỗi

> **Nhóm chuyên môn:** F&B, Nhà hàng, Khách sạn & Du lịch | **Repository:** `vbc-official/fnb-central-kitchen-commissary`

## 1. Khi nào kích hoạt
- Chuỗi F&B mở rộng từ 3 đến 5 cửa hàng trở lên và gặp khó khăn về đồng nhất hương vị giữa các chi nhánh.
- Chi phí mặt bằng bếp và nhân sự bếp có tay nghề cao tại từng điểm bán quá đắt đỏ, cần gom công đoạn sơ chế và nấu sốt về 1 điểm tập trung.
- Chuẩn bị xây dựng xưởng chế biến tập trung đạt chuẩn ATTP/HACCP để cung ứng bán thành phẩm cho hệ thống chi nhánh hoặc nhượng quyền.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Quy chuẩn kỹ thuật và điều kiện ATTP đối với cơ sở sản xuất, chế biến thực phẩm tập trung (Nghị định 15/2018/NĐ-CP, TCVN 5603:2023 về HACCP).
- Nguyên tắc hạch toán giá thành sản xuất tập trung và giá chuyển giao nội bộ (Internal Transfer Pricing) giữa Bếp trung tâm và Chi nhánh.
- Quản lý chuỗi cung ứng lạnh (Cold Chain Logistics) và truy xuất nguồn gốc lô sản xuất (Batch Traceability).

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Số lượng & vị trí điểm bán** | Số cửa hàng hiện tại và kế hoạch mở rộng trong 12-24 tháng tới, khoảng cách di chuyển từ bếp trung tâm. |
| **Danh mục bán thành phẩm (SKUs)** | Các loại nước dùng, sốt nền, thịt tẩm ướp, bánh, nguyên liệu sơ chế cần sản xuất tập trung. |
| **Công suất sản xuất mục tiêu** | Sản lượng trung bình và tối đa (kg, lít, phần) cần cung ứng mỗi ngày/tuần cho toàn hệ thống. |
| **Yêu cầu bảo quản & hạn dùng** | Dạng thành phẩm giao (tươi mát 0-4 độ C, cấp đông -18 độ C hay nhiệt độ thường) và thời hạn sử dụng. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Phân loại mức độ tập trung hóa (Centralization Scope)
  - Đánh giá từng nhóm món để quyết định: công đoạn nào làm ở Bếp trung tâm (nấu nước dùng, làm sốt, tẩm ướp, cắt thái) và công đoạn nào làm tại cửa hàng (nướng, chiên, trụng, trình bày).
  - Đảm bảo sản phẩm sau khi vận chuyển và gia nhiệt lại tại cửa hàng vẫn giữ được tối thiểu 90-95% chất lượng như nấu tại chỗ.

### Bước 2: Hoạch định công suất, mặt bằng và dây chuyền thiết bị công nghiệp
  - Tính toán công suất thiết bị (nồi nấu cánh khuấy, máy hút chân không, tủ cấp đông nhanh Blast Chiller, kho lạnh) với hệ số dự phòng tăng trưởng 30-50%.
  - Thiết kế mặt bằng 1 chiều quy mô công nghiệp: Khu nhập hàng -> Kho lạnh/khô -> Sơ chế -> Chế biến nhiệt -> Làm nguội nhanh -> Đóng gói dán nhãn -> Kho xuất hàng.

### Bước 3: Thiết lập chu trình Đặt hàng - Sản xuất - Giao nhận (Order-to-Delivery)
  - Quy định giờ chốt đơn (Cut-off Time) của các cửa hàng (ví dụ trước 16h00 hôm trước) để Bếp trung tâm tổng hợp kế hoạch sản xuất và xuất kho.
  - Tổ chức tuyến xe giao hàng lạnh (hoặc thùng bảo ôn đạt chuẩn nhiệt độ) theo khung giờ cố định trước giờ mở cửa của các chi nhánh.

### Bước 4: Xây dựng cơ chế giá chuyển giao nội bộ (Transfer Price) và truy xuất lô
  - Tính giá thành sản xuất tại Bếp trung tâm (nguyên liệu + nhân công trực tiếp + khấu hao/điện nước phân bổ) và xác định giá chuyển giao về chi nhánh (tại giá vốn hoặc cộng % phí vận hành).
  - Gắn mã lô sản xuất (Batch Code), ngày sản xuất và hạn sử dụng trên mọi túi/thùng hàng xuất đi để dễ dàng thu hồi nếu có sự cố.

### Bước 5: Kiểm soát chất lượng (QA/QC) và đo lường hiệu quả chuỗi
  - Thực hiện kiểm tra cảm quan, độ Brix/pH (nếu cần) và lưu mẫu từng lô sản xuất tại Bếp trung tâm.
  - Đo lường tỷ lệ giao hàng đúng giờ đủ lượng (OTIF - On Time In Full) và tỷ lệ hàng lỗi trả về từ các chi nhánh.

## 5. Công thức & Quy tắc kiểm soát
- Giá thành đơn vị Bếp trung tâm = (Chi phí NVL trực tiếp + Nhân công sản xuất + Chi phí chung phân bổ) / Tổng sản lượng thành phẩm đạt chuẩn.
- Chỉ số OTIF (On-Time In-Full) = (Số đơn giao đúng giờ và đủ số lượng / Tổng số đơn đặt hàng) x 100% (mục tiêu >= 98%).
- Quy tắc làm nguội an toàn thực phẩm (2-Stage Cooling): Giảm nhiệt độ thực phẩm nấu chín từ 60 độ C xuống 21 độ C trong vòng 2 giờ, và từ 21 độ C xuống dưới 5 độ C trong 4 giờ tiếp theo trước khi đóng gói.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Làm nguội thực phẩm chậm ở nhiệt độ phòng rồi mới cho vào tủ mát, tạo vùng nhiệt độ nguy hiểm (5-60 độ C) khiến vi khuẩn sinh sôi và đồ ăn nhanh bị chua.
- [!] Không tách bạch P&L của Bếp trung tâm với các cửa hàng bán lẻ, dẫn đến không biết bếp trung tâm đang vận hành hiệu quả hay bị đội chi phí.
- [!] Thiếu quy định giờ chốt đơn (Cut-off Time) khiến cửa hàng đặt hàng lắt nhắt, làm bếp trung tâm phải nấu bổ sung liên tục và tăng chi phí vận chuyển.

### Checklist đầu ra bắt buộc
- [ ] Bản mô tả mô hình vận hành Bếp trung tâm (Central Kitchen Operating Model) và sơ đồ phân luồng 1 chiều.
- [ ] Danh mục SKUs sản xuất tập trung kèm quy cách đóng gói, nhiệt độ bảo quản và hạn sử dụng.
- [ ] Quy trình Đặt hàng - Sản xuất - Giao nhận nội bộ và Mẫu phiếu xuất/nhập kho có mã lô.
- [ ] Bảng tính giá thành sản xuất và cơ chế giá chuyển giao nội bộ cho các chi nhánh.
