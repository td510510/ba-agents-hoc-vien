# Hướng dẫn sử dụng tool BA Multi-Agent

> **Bản học viên:** các agent trong `.claude/agents/` là bộ khung, bạn tự viết ở module 3-8. Ví dụ nhắc `runs/refund-case1` là kết quả của bản giảng viên và không có trong repo này.


Tool biến yêu cầu thô (email, biên bản họp, chat, ghi chú) thành ticket Functional Requirement và file CSV cho Jira. AI soạn thảo, **bạn quyết định** ở hai điểm dừng.

> **Tình trạng:** các agent và script đã chạy thử trên một case. Các slash command (`/ba-...`) **chưa được chạy thử**. Nếu command lỗi, xem mục 9 để gọi agent trực tiếp.

## 1. Cần có
- Claude Code, đăng nhập bằng tài khoản subscription (`/login`).
- Python 3 (đã thử trên 3.14), không cần cài thêm thư viện.
- Tài liệu đầu vào dạng text (`.txt`, `.md`). Định dạng khác chưa được thử.

**Ẩn danh dữ liệu khách hàng trước khi đưa vào `inputs/`.**

## 2. Cấu hình cho dự án của bạn (làm một lần)

| File | Sửa gì |
|---|---|
| `CLAUDE.md` | Mục "Cấu hình dự án": domain, ngôn ngữ ticket |
| `.claude/skills/fr-standard/glossary.md` | Thuật ngữ, vai trò, trạng thái của bạn |
| `.claude/skills/fr-standard/template.md` | Khung ticket. Đổi tiêu đề section thì sửa cả `SECTIONS` trong `scripts/validate_fr.py` |
| `.claude/skills/fr-standard/rubric.md` | Tiêu chí chấm |

Sau khi sửa file trong `.claude/`, **thoát và mở lại Claude Code**.

## 3. Quy trình

```
/ba-run → [bạn trả lời câu hỏi] → /ba-decompose → [bạn duyệt backlog] → /ba-write → /ba-export
```

Đặt tài liệu vào một thư mục, ví dụ `inputs/du-an-x/`, rồi mở Claude Code **tại thư mục gốc của repo**:

```bash
cd D:\Study\Teach\agents
claude
```

Chọn một tên cho lần chạy (ví dụ `du-an-x`). Mọi kết quả nằm trong `runs/du-an-x/`.

### Bước 1. Phân tích và đặt câu hỏi
```
/ba-run du-an-x inputs/du-an-x
```
Tạo `sources.md`, `model.yaml`, `questions.md` rồi **dừng**.

### Bước 2. Trả lời câu hỏi (CHECKPOINT 1)
Đọc `questions.md`, tạo file `runs/du-an-x/answers.md`, mỗi câu một dòng:

```
Q-001: Đơn lớn là số tiền xin hoàn trên 3.000.000đ
Q-002: OK
Q-003: Không, CSKH chỉ chấp thuận hoặc từ chối
```

| Loại câu hỏi | Cách trả lời |
|---|---|
| **Loại D** (chọn hành vi) | `OK` để nhận gợi ý, hoặc viết đáp án của bạn |
| **Loại V** (con số: ngưỡng, thời hạn, thời gian lưu...) | **Bắt buộc** ghi giá trị cụ thể, `OK` không hợp lệ |

- Đọc kỹ gợi ý trước khi gõ `OK`: gõ `OK` nghĩa là bạn xác nhận nó.
- Câu `HIGH` phải trả lời hết, nếu không bước sau sẽ dừng.
- Chưa biết đáp án thì hỏi stakeholder, đừng đoán.

### Bước 3. Chia phạm vi
```
/ba-decompose du-an-x
```
Tạo `backlog.yaml` gồm epic, feature, FR và sổ business rule.

### Bước 4. Duyệt backlog (CHECKPOINT 2)
Kiểm tra trong `backlog.yaml`:
- [ ] Đủ phạm vi, mục `out_of_scope` đúng ý bạn.
- [ ] FR không quá to (quá khoảng 10 rule thì cân nhắc tách) và không vụn.
- [ ] Ưu tiên `Must/Should/Could` hợp lý.
- [ ] Đọc `business_rules`, đây là nội dung sẽ đi vào ticket.

Nên nhờ Claude sửa (ví dụ "gộp FR-005 vào FR-002") thay vì sửa tay. Không đổi mã đã cấp; FR bỏ đi thì đặt `status: deprecated`.

### Bước 5. Viết và chấm ticket
```
/ba-write du-an-x FR-002 FR-012
```
**Nên chỉ định 2–3 FR mỗi lượt.** Bỏ danh sách ID thì tool viết toàn bộ backlog, rất tốn quota.

FR liên quan nhau (duyệt và từ chối, các FR phụ thuộc nhau) được viết **lần lượt**, để dùng chung câu thông báo và thao tác. FR độc lập mới viết song song.

Mỗi ticket được viết, kiểm tra, chấm và sửa tối đa 2 vòng, sau đó kiểm chéo cả bộ.

**Kết quả sau 2 vòng có thể vẫn chưa đạt** (dưới 14/16). Khi đó tool dừng, các lỗi còn lại nằm trong `review.md` thành câu hỏi mở (OQ-R...). Lỗi do backlog (thiếu rule, sai phụ thuộc) bạn phải sửa ở `backlog.yaml` rồi viết lại ticket. `/ba-export` sẽ từ chối xuất cho đến khi hết ticket chưa đạt.

Đọc:
- `review.md`: điểm từng ticket và câu hỏi còn mở.
- `consistency.md`: mâu thuẫn giữa các ticket. Nếu báo thiếu file của FR bạn chưa viết thì bỏ qua được.
- Các file trong `fr/`: **đọc trước khi dùng**, đặc biệt section 11.

### Bước 6. Xuất
```
/ba-export du-an-x
```
Lệnh dừng nếu còn ticket `REVISE` hoặc lỗi nhất quán nghiêm trọng.

| File trong `export/` | Dùng để |
|---|---|
| `jira.csv` | Nhập vào Jira |
| `traceability.csv` | Truy ticket về nguồn, đáp án, rule |
| `open-questions.md` | Danh sách việc cần hỏi tiếp |

## 4. Nhập vào Jira
1. Tạo trước các epic trong Jira.
2. Đổi cột `Epic Link` (`EP-01`...) thành mã epic thật.
3. Vào công cụ nhập CSV của Jira, ánh xạ `Summary`, `Description`, `Priority`, `Labels`, `Epic Link`.
4. Thử trên **dự án nháp** trước. Việc nhập chưa được kiểm thử, và tên menu hay trường có thể khác tùy bản Jira.

## 5. Đọc một ticket

| Ký hiệu | Nghĩa |
|---|---|
| `S-012` | Đoạn nguồn trong `sources.md` |
| `A-005` | Đáp án của câu `Q-005` |
| `BR-007` | Business rule trong `backlog.yaml` |
| `[ASSUMPTION]` | AI suy diễn, **cần người xác nhận** |
| `[OPEN]` | Chưa có đáp án |

Ticket còn `[ASSUMPTION]` hoặc `[OPEN]` chưa nên giao cho dev.

## 6. Sửa và chạy lại

| Tình huống | Cách làm |
|---|---|
| Sửa tay ticket | `/ba-review du-an-x` |
| Chỉ kiểm tra cấu trúc (không tốn quota) | `python scripts/validate_fr.py runs/du-an-x` |
| Kiểm tra cả bộ với backlog | thêm `--all` |
| Làm lại một bước | Đổi tên file output của bước đó (ví dụ `questions.md` thành `questions.old.md`), chạy lại command. Nhớ xem các file phía sau có cần làm lại không |
| Đổi một đáp án | Sửa `answers.md`, chạy lại `/ba-decompose`, rồi `/ba-write` các FR có rule bị ảnh hưởng |
| Hết quota giữa chừng | Chờ quota hồi, chạy lại command, tool tiếp tục từ file còn thiếu |

## 7. Tiết kiệm quota
- Chi phí đã đo (token của subagent, **mỗi case chỉ chạy một lần nên chưa biết độ dao động**):

| Case | Phạm vi | Khoảng |
|---|---|---|
| 1 | 3 ticket, đủ pipeline và xuất Jira | 0,6–0,8 triệu |
| 2 | 2 ticket, 3 vòng viết, sửa tay, consistency | 1,1 triệu |
| 4 | 3 ticket, kèm decompose và 2 vòng review | 0,6 triệu |

- Mỗi ticket tốn khoảng 0,2–0,5 triệu token tính cả review; backlog lớn (16–23 FR) ước khoảng 4 triệu. Đừng viết cả backlog trong một lượt.
- Viết 2–3 FR mỗi lượt. Kiểm tra cấu trúc bằng script trước khi gọi critic.
- Nếu tài khoản không dùng được Opus, đổi `model: opus` thành `model: sonnet` trong `.claude/agents/`. Chất lượng chấm có thể giảm.

## 8. Giới hạn đã biết
- Điểm của critic không thay được việc người đọc ticket.
- Ticket viết song song có thể dùng câu thông báo khác nhau cho cùng tình huống. Với các FR liên quan chặt, hãy viết **lần lượt từng cái**.
- Decomposer có thể gán thiếu hoặc thừa rule cho FR. Các lỗi này chỉ lộ ra khi viết ticket, nên viết thử 2 FR rồi mới viết tiếp.
- Writer có thể tự thêm thao tác không có trong nguồn (ví dụ "Nhận xử lý") hoặc sửa chữ của rule để qua validator. Critic bắt được, nhưng bạn cần đọc phần `[ASSUMPTION]` và `[OPEN]`.
- Kết quả các lần chạy thử (mỗi case một lần):
  - Case 1: 3/3 ticket đạt sau vòng 2.
  - Case 2: 0/2 đạt sau 2 vòng tự động (13/16 và 12/16); sau khi sửa tay các lỗi nhỏ và chỉnh backlog thì 2/2 đạt (15/16 và 14/16), nhưng consistency vẫn tìm ra 1 lỗi nghiêm trọng nên không xuất.
  - Case 4: 2/3 đạt; ticket còn lại giảm từ 13/16 xuống 12/16 ở vòng 2 vì bản sửa tạo thêm phụ thuộc mới.
  Đừng kỳ vọng mọi ticket đạt sau 2 vòng, và đừng kỳ vọng vòng sửa nào cũng tăng điểm.
- Ticket phi chức năng (hiệu năng, số người dùng): dùng `template-nfr.md` (writer tự chọn khi tiêu đề bắt đầu "NFR -"). Thử trên case 4: điểm 13/16 (không vượt bản dùng template thường), tốt hơn ở tính kiểm thử được nhưng vẫn còn scenario chỉ là quy tắc chấm. Validator chỉ yêu cầu `@happy` và `@exception` cho NFR.
- Báo cáo của writer có thể lệch với file thật (ví dụ báo đã đổi tag nhưng file không đổi). Đối chiếu với file.
- Validator so ticket với `backlog.yaml` (BR, nguồn, phụ thuộc) và kiểm mã nguồn S-/A- nhắc trong thân ticket có nằm ở front matter (V5). Lệnh `python scripts/validate_fr.py --model runs/<run>` kiểm truy vết của `model.yaml` về `sources.md`. Validator **không** đánh giá nội dung có đúng nghiệp vụ hay không.
- Ticket có nhiều rule trở nên rất dài.
- Chạy không tương tác (`claude -p`) chưa được thử. Kiểm tra điều khoản subscription trước khi tự động hóa.

## 9. Xử lý sự cố

| Triệu chứng | Nguyên nhân và cách xử lý |
|---|---|
| Không thấy command `/ba-...` | Claude Code không mở tại thư mục gốc repo. Mở lại đúng chỗ |
| Command lỗi | Gọi trực tiếp: "Dùng agent `gap-hunter` cho run du-an-x". Thứ tự: intake → extractor → gap-hunter → decomposer → fr-writer → critic → consistency → exporter |
| Sửa prompt mà kết quả không đổi | Thoát và mở lại Claude Code |
| Hook báo `can't open file ... validate_fr.py` | Kiểm tra `.claude/settings.json` dùng `$CLAUDE_PROJECT_DIR`, rồi mở lại Claude Code |
| Validator báo "từ mơ hồ" | Thay bằng số đo, hoặc đưa thành câu hỏi mở |
| Validator báo "BR không có trong business_rules" | Writer tự đặt mã. Dùng mã trong sổ, hoặc bổ sung rule vào backlog |
| Validator báo "nội dung BR không khớp nguyên văn", "sources khác backlog", hoặc "dòng Phụ thuộc phải đúng depends_on" | Ticket lệch backlog. Sửa ticket cho khớp backlog; nếu backlog sai thì sửa backlog trước rồi viết lại |
| `/ba-export` từ chối xuất | Xem `review.md` và `consistency.md`, sửa, rồi `/ba-review` |
