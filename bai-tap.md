# Bài tập và tiêu chí theo module

Mỗi module có **Đề bài** và **Tiêu chí**. Tiêu chí đánh dấu ★ là bắt buộc. Module đạt khi đạt mọi tiêu chí ★ và ít nhất một nửa số tiêu chí còn lại.

> Chỉ dùng dữ liệu mẫu hoặc dữ liệu **đã ẩn danh**. Không dán dữ liệu khách hàng thật vào `inputs/`.

---

## Module 0 — Khởi động
**Đề bài:** (1) Đăng nhập bằng tài khoản subscription, không đặt API key. (2) Nhờ Claude tóm tắt `inputs/case2-meeting/transcript.txt`. (3) Thêm một quy tắc vào `CLAUDE.md`, chạy lại, mô tả điều thay đổi.

| Tiêu chí | Bắt buộc |
|---|---|
| ★ Chứng minh không dùng API key (chụp màn hình trạng thái đăng nhập hoặc chỉ ra biến môi trường trống) | ★ |
| Chỉ ra đúng một thay đổi trong câu trả lời do quy tắc mới | ★ |
| Mở được `/usage` và đọc được mức đã dùng | |
| Nêu được hai việc không được làm với dữ liệu khách hàng thật | |


---

## Module 1 — Phân rã quy trình BA
**Đề bài:** Vẽ pipeline cho quy trình từ yêu cầu thô đến ticket. Với mỗi agent ghi: input, output (một file), tool, model, và một dòng "KHÔNG được làm".

| Tiêu chí | Bắt buộc |
|---|---|
| ★ Mỗi agent có đúng một trách nhiệm và đúng một file output | ★ |
| ★ Có ít nhất hai điểm dừng cho người (trước khi viết ticket, và duyệt phạm vi) | ★ |
| Giao tiếp giữa agent qua file, không qua trí nhớ hội thoại | |
| Chọn model nhẹ cho việc cơ học, model mạnh cho việc phán đoán, có nêu lý do | |
| Nêu ít nhất một việc giữ cho người, không giao agent | |


---

## Module 2 — Chuẩn "FR tốt"
**Đề bài:** (1) Tự tìm lỗi trong `examples/bad-FR.md` trước khi xem chú thích. (2) Viết tay một FR cho case 1 theo template, không dùng AI. (3) Hai người chấm chéo bằng `rubric.md`.

| Tiêu chí | Bắt buộc |
|---|---|
| ★ Ticket tay đủ 12 section, qua `scripts/validate_fr.py` | ★ |
| ★ Mọi con số/ngưỡng có giá trị cụ thể hoặc đưa vào mục 11 | ★ |
| Mỗi scenario có Given/When/Then đầy đủ và có ít nhất một scenario biên | |
| Hai người chấm lệch không quá 2 điểm trên 16; nếu lệch hơn, đã sửa chỗ mơ hồ của rubric | |
| Nêu được một chỗ template FR không hợp với yêu cầu phi chức năng (giảng viên sẽ phát ví dụ ở cuối module) | |


---

## Module 3 — Intake và Extractor
**Đề bài:** Viết `intake` và `extractor`, chạy trên case 1 và case 2. Kiểm tra truy vết. Tham chiếu định dạng ở `mau/` (README của thư mục đó nêu rõ được và không được làm gì với mẫu) và bảng quy tắc theo agent trong `CLAUDE.md`.

| Tiêu chí | Bắt buộc |
|---|---|
| ★ Mọi mục trong `model.yaml` có `src` trỏ về S-xxx | ★ |
| ★ Case 2 ra đúng 2 mâu thuẫn (7 ↔ 14 ngày VIP; 3 ↔ 5 triệu) | ★ |
| Không có suy diễn không gắn nhãn `assumption`/`confidence` | |
| Từ mơ hồ ("nhanh", "thân thiện") được đánh dấu | |
| Chạy trên case 4 (inputs/case4-traps): lưu vĩnh viễn ↔ xóa 24 giờ, và real-time ↔ cuối ngày được ghi là conflict; Redis không bị xếp là yêu cầu nghiệp vụ | |


---

## Module 4 — Gap Hunter và CHECKPOINT 1
**Đề bài:** (1) Tự liệt kê câu hỏi cho case 1 trong 15 phút, không AI. (2) Viết `gap-hunter`, chấm bằng đáp án chuẩn do giảng viên phát khi nộp bài. (3) Sửa prompt đúng một lần, chấm lại. (4) Tự điền `answers.md`.

| Tiêu chí | Bắt buộc |
|---|---|
| ★ Phủ ≥ 80% đáp án chuẩn | ★ |
| ★ 0 con số tự bịa trong câu Loại V (ngưỡng, SLA, thời hạn lưu) | ★ |
| ★ Hai mâu thuẫn trong brief (nếu có) đều thành câu hỏi riêng | ★ |
| Câu hỏi không chứa thuật ngữ kỹ thuật (bảng, API, framework, tên công nghệ) | |
| Mỗi câu có nguồn, lý do quan trọng, người nên hỏi | |
| Trả lời của học viên: câu Loại V có giá trị cụ thể, không gõ "OK" | |
| Báo cáo được số liệu trước và sau khi sửa prompt, và nói rõ giới hạn của phép đo (đáp án chuẩn có phần "học tủ") | |


---

## Module 5 — Decomposer và CHECKPOINT 2
**Đề bài:** Chạy decomposer cho một run đã có `answers.md`, sửa tay `backlog.yaml`, chọn 2–3 FR để viết. Bảo vệ cách chia trước lớp.

| Tiêu chí | Bắt buộc |
|---|---|
| ★ Không có phụ thuộc vòng giữa các FR | ★ |
| ★ Mọi BR thuộc ít nhất một FR, **hoặc** được ghi rõ là ngoài phạm vi kèm lý do | ★ |
| ★ Mỗi BR chỉ gán cho FR mà kết quả thật sự phụ thuộc vào nó (kiểm tra bằng cách tìm BR gắn cho 4 FR trở lên) | ★ |
| Giải thích được một lần tách hoặc gộp bằng actor, trigger, cơ chế | |
| Chỉ ra hệ quả của `out_of_scope` đối với yêu cầu gốc (ví dụ: yêu cầu nào không còn ticket nào?) | |
| Không có tên công nghệ hay giải pháp trong tiêu đề/FR | |


---

## Module 6 — FR Writer
**Đề bài:** Viết 2 FR liên quan **tuần tự**. So với ticket gold tay. Trả lời: AI thêm gì mình quên, và thêm gì không nên thêm?

| Tiêu chí | Bắt buộc |
|---|---|
| ★ Hai ticket dùng thông báo, tên thao tác, vai trò **giống từng ký tự** | ★ |
| ★ Mọi giả định gắn `[ASSUMPTION]` và có dòng ở mục 11 | ★ |
| ★ Mọi mã BR trong ticket nằm trong `rules` của backlog, chép nguyên văn | ★ |
| Không có chi tiết (trường dữ liệu, hành động) ngoài nguồn mà không gắn nhãn | |
| Section 10: dòng "Phụ thuộc" đúng `depends_on`; FR chỉ liên quan ghi ở dòng "Liên quan" | |
| Đã đối chiếu **báo cáo của writer với file thật** và nêu ít nhất một chỗ báo cáo và file lệch nhau (nếu có) | |
| Trả lời được: ticket có 11 `[ASSUMPTION]` đã sẵn sàng cho dev chưa? (Chưa, đó là danh sách việc phải hỏi.) | |


---

## Module 7 — Critic, Consistency, Hooks
**Đề bài:** (1) Cố ý làm hỏng một ticket (xóa `When`, thêm "nhanh chóng"), chạy validator. (2) Cấu hình hook `PostToolUse` bằng `$CLAUDE_PROJECT_DIR`. (3) Cài một chi tiết bịa vào ticket, xem critic có bắt không. (4) Chạy `consistency`. (5) Viết một kiểm tra mới cho validator.

| Tiêu chí | Bắt buộc |
|---|---|
| ★ Validator bắt cả hai lỗi cố ý ở bước (1) | ★ |
| ★ Hook chạy được khi thư mục làm việc đổi (thử bằng `cd` sang thư mục con) | ★ |
| ★ Phân loại đúng: kiểm tra nào cho code, nào cho LLM, với lý do | ★ |
| Ghi lại critic có bắt được chi tiết bịa hay không, **không điều chỉnh để ra kết quả đẹp** | |
| Kiểm tra mới ở bước (5) có **ca dương và ca âm** (ca âm: lỗi thật bị bắt; ca dương: ticket đúng vẫn qua) | |
| Nêu được hai giới hạn: critic cũng là LLM; vòng sửa tối đa 2 | |

---

## Module 8 — Điều phối và tích hợp
**Đề bài:** (1) Chạy `/ba-run` → trả lời → `/ba-decompose` → duyệt → `/ba-write` → `/ba-export`. (2) Xóa một file trung gian, chạy lại, kiểm tra chỉ bước đó chạy. (3) Đổi một đáp án, tìm mọi FR bị ảnh hưởng qua mã BR. (4) Nhập `jira.csv` vào dự án Jira **thử**.

| Tiêu chí | Bắt buộc |
|---|---|
| ★ Pipeline dừng đúng ở hai checkpoint, không tự vượt | ★ |
| ★ Chỉ ra đúng danh sách FR bị ảnh hưởng khi đổi một đáp án | ★ |
| Chạy lại chỉ bước bị xóa, không chạy lại toàn bộ | |
| Export bị từ chối khi còn FR chưa đạt, và học viên giải thích được vì sao đó là hành vi đúng | |
| `jira.csv` nhập được vào Jira thử; ghi lại cột phải ánh xạ lại (Epic Link `EP-01` không phải mã Jira thật) | |


---

## Module 9 — Đánh giá và vận hành
**Đề bài:** Chọn một thay đổi prompt. Đo trước và sau trên cùng một case, **chạy mỗi bản 3 lần** để thấy độ dao động. Ghi vào `evals/results.md`.

| Tiêu chí | Bắt buộc |
|---|---|
| ★ Có số đo trước/sau (phủ, số bịa, điểm rubric, token), không chỉ nhận xét | ★ |
| ★ Báo cáo độ dao động giữa 3 lần chạy | ★ |
| ★ Nêu ít nhất một điều **chưa đo được** hoặc giới hạn của phép đo | ★ |
| Kết luận không vượt quá số liệu (ví dụ không kết luận từ một lần chạy) | |
| Chi phí tính theo token trên mỗi ticket đạt, không chỉ mỗi ticket | |
| Có kế hoạch ẩn danh dữ liệu và lưu phiên bản prompt | |


---

## Capstone
**Đề bài:** mang một yêu cầu thật **đã ẩn danh**; ước lượng thời gian làm tay; chạy pipeline; ghi thời gian, token, số câu hỏi hữu ích; trình bày một chỗ AI giúp rõ rệt, một chỗ AI sai, một thay đổi đã làm kèm số đo.

| Tiêu chí | Bắt buộc |
|---|---|
| ★ Dữ liệu đầu vào đã ẩn danh, có người ký xác nhận | ★ |
| ★ Có số đo thật (thời gian, token) thay vì cảm nhận | ★ |
| ★ Có một chỗ **AI sai** được phát hiện bằng đối chiếu với nguồn, không phải do đoán | ★ |
| Mọi đáp án trong `answers.md` là của người có thẩm quyền, hoặc được gắn nhãn giả định | |
| Tối đa 2 ticket được viết đầy đủ (giới hạn quota) | |
| Một đề xuất cải tiến cho pipeline, có kèm cách kiểm chứng | |

