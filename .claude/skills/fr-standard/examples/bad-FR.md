# Ví dụ XẤU (bài tập module 2: tự tìm lỗi; giảng viên phát bản có chú thích sau)

```
FR-001: Hoàn tiền
Khách hàng có thể yêu cầu hoàn tiền nhanh chóng và dễ dàng.
Hệ thống kiểm tra đơn hàng phù hợp rồi gọi API /refund để tạo bản ghi
trong bảng refund_requests.
Nếu quá hạn thì từ chối.
Hệ thống gửi email xác nhận trong 5 phút.
Scenario: hoàn tiền thành công
  Then hệ thống xử lý thành công
```

