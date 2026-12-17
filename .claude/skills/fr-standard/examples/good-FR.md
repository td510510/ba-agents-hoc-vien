---
id: FR-001
title: Khách hàng gửi yêu cầu hoàn tiền cho đơn đã giao
epic: EP-01
priority: Must
status: approved
sources: S-001, S-004, S-006, A-001, A-002
---

## 1. Context & User Story
- **Vấn đề/giá trị nghiệp vụ:** Khách hàng hiện phải gọi điện để xin hoàn tiền, CSKH nhập tay (S-001). Cho phép tự gửi yêu cầu để giảm tải CSKH.
- **Actor:** Khách hàng đã đăng nhập.
- **User story:** Là khách hàng, tôi muốn gửi yêu cầu hoàn tiền cho đơn đã giao để nhận lại tiền khi sản phẩm không đạt kỳ vọng.
- **Trigger:** Khách hàng chọn "Yêu cầu hoàn tiền" tại chi tiết đơn hàng.

## 2. Preconditions & Postconditions
- **Tiền điều kiện:** Khách hàng đã đăng nhập; đơn hàng thuộc về khách hàng đó; đơn ở trạng thái "Đã giao".
- **Hậu điều kiện (thành công):** Tồn tại yêu cầu hoàn tiền ở trạng thái "Mới" gắn với đơn; đơn không thể gửi thêm yêu cầu thứ hai.
- **Hậu điều kiện (thất bại):** Không tạo yêu cầu; dữ liệu đơn hàng không đổi.

## 3. Main Flow
1. Khách hàng mở chi tiết đơn hàng và chọn "Yêu cầu hoàn tiền".
2. Hệ thống kiểm tra điều kiện hoàn tiền (BR-001, BR-002) và hiển thị biểu mẫu.
3. Khách hàng chọn lý do và nhập mô tả, rồi chọn "Gửi".
4. Hệ thống kiểm tra dữ liệu (mục 6), tạo yêu cầu trạng thái "Mới" và hiển thị mã yêu cầu.

## 4. Alternative & Exception Flows
- **A1** (tại bước 3): Khách hàng chọn "Hủy" → quay lại chi tiết đơn, không tạo yêu cầu.
- **E1** (tại bước 2, quá hạn): hiển thị "Đơn hàng đã quá 7 ngày kể từ ngày giao, không thể yêu cầu hoàn tiền." (BR-001)
- **E2** (tại bước 2, đã có yêu cầu): hiển thị "Đơn hàng này đã có yêu cầu hoàn tiền." (BR-002)
- **E3** (tại bước 4, thiếu lý do): hiển thị "Vui lòng chọn lý do hoàn tiền."

## 5. Business Rules
- **BR-001:** Chỉ cho gửi yêu cầu khi thời điểm gửi ≤ 7 ngày × 24 giờ kể từ thời điểm đơn chuyển "Đã giao". (src: S-004, A-001)
- **BR-002:** Mỗi đơn hàng chỉ có tối đa 1 yêu cầu hoàn tiền đang hoạt động hoặc đã hoàn tất. (src: S-006, A-002)

## 6. Data & Validation
| Trường | Kiểu | Bắt buộc | Quy tắc validate | Thông báo lỗi |
|--------|------|----------|------------------|---------------|
| Lý do | Danh sách chọn | Có | Một trong: Hàng lỗi, Sai mô tả, Giao thiếu, Khác | "Vui lòng chọn lý do hoàn tiền." |
| Mô tả | Văn bản | Có nếu Lý do = Khác | 10–500 ký tự | "Mô tả phải từ 10 đến 500 ký tự." |

## 7. Permissions & Audit
- **Ai được phép:** chỉ chủ sở hữu đơn hàng.
- **Ghi log/audit:** ghi mã yêu cầu, mã đơn, mã khách hàng, thời điểm gửi, lý do. (Thời gian lưu: xem mục 11, [OPEN] #1.)

## 8. Acceptance Criteria
```gherkin
@happy
Scenario: Gửi yêu cầu hoàn tiền thành công   # BR-001, BR-002
  Given đơn DH-100 của khách A chuyển "Đã giao" cách đây 3 ngày và chưa có yêu cầu hoàn tiền
  When khách A chọn lý do "Hàng lỗi" và gửi yêu cầu
  Then hệ thống tạo yêu cầu trạng thái "Mới" cho DH-100 và hiển thị mã yêu cầu

@alternative
Scenario: Gửi vào đúng ngày cuối của thời hạn   # BR-001
  Given đơn DH-101 chuyển "Đã giao" cách đây đúng 7 ngày 0 giờ
  When khách hàng gửi yêu cầu với lý do "Giao thiếu"
  Then hệ thống tạo yêu cầu trạng thái "Mới"

@exception
Scenario: Từ chối khi quá hạn   # BR-001
  Given đơn DH-102 chuyển "Đã giao" cách đây 7 ngày 1 giờ
  When khách hàng chọn "Yêu cầu hoàn tiền"
  Then hệ thống hiển thị "Đơn hàng đã quá 7 ngày kể từ ngày giao, không thể yêu cầu hoàn tiền." và không tạo yêu cầu

@exception
Scenario: Từ chối khi đã có yêu cầu   # BR-002
  Given đơn DH-103 đã có yêu cầu hoàn tiền trạng thái "Đang xử lý"
  When khách hàng chọn "Yêu cầu hoàn tiền"
  Then hệ thống hiển thị "Đơn hàng này đã có yêu cầu hoàn tiền." và không tạo yêu cầu thứ hai

@exception
Scenario: Thiếu mô tả khi chọn lý do Khác
  Given khách hàng đang ở biểu mẫu với lý do "Khác"
  When khách hàng nhập mô tả 9 ký tự và gửi
  Then hệ thống hiển thị "Mô tả phải từ 10 đến 500 ký tự."
```

## 9. NFR
- Hiển thị biểu mẫu ≤ 2 giây ở phân vị 95 với tải 200 người dùng đồng thời. (src: A-003)

## 10. Dependencies & Out of Scope
- **Phụ thuộc:** trạng thái đơn hàng "Đã giao" (hệ thống đơn hàng).
- **Ngoài phạm vi:** hoàn tiền một phần; hoàn tiền cho đơn chưa giao (S-012).

## 11. Assumptions & Open Questions
| # | Loại | Nội dung | Chủ sở hữu | Hạn |
|---|------|----------|------------|-----|
| 1 | [OPEN] | Thời gian lưu log audit chưa được xác định | Pháp chế | 2026-01-20 |

## 12. Traceability
- Nguồn: S-001, S-004, S-006, S-012
- Câu trả lời đã duyệt: A-001, A-002, A-003
- Business rules: BR-001, BR-002
