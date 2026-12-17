# BA Multi-Agent Pipeline — Project Context

Pipeline biến yêu cầu thô (`inputs/`) thành ticket Functional Requirement (FR) đầy đủ.
Mọi kết quả của một lần chạy nằm trong `runs/<run-name>/`.

## Cấu hình dự án (SỬA PHẦN NÀY CHO DỰ ÁN CỦA BẠN)

- **Ngôn ngữ nội dung ticket:** Tiếng Việt (giữ nguyên tiêu đề section bằng tiếng Anh để validator nhận diện).
- **Domain:** Thương mại điện tử — quy trình đơn hàng và hoàn tiền.
- **Tiền tố ID:** `FR-` (ví dụ `FR-001`). Epic: `EP-01`. Business rule: `BR-001`. Nguồn: `S-001`.
- **Công cụ ticket:** Jira (xuất CSV).
- **Glossary:** xem `.claude/skills/fr-standard/glossary.md`.

## Quy tắc bất biến (mọi agent phải tuân thủ)

1. **Không bịa.** Mọi chi tiết trong model/ticket phải trỏ về `source-id` (S-xxx) hoặc câu trả lời trong `answers.md` (A-xxx). Không có nguồn thì ghi `[ASSUMPTION]` và đưa vào Open Questions.
2. **Không trộn giải pháp kỹ thuật vào yêu cầu** (không nêu tên bảng DB, framework, API nội bộ) trừ khi nguồn bắt buộc.
3. **Mọi con số/ngưỡng phải có giá trị cụ thể.** Từ mơ hồ ("nhanh", "thân thiện", "nhiều") là lỗi, hãy chuyển thành câu hỏi.
4. **Giao tiếp giữa agent qua file** trong `runs/<run>/`, không dựa vào trí nhớ hội thoại.
5. **ID ổn định.** Không đổi ID đã cấp. Chạy lại chỉ được thêm ID mới hoặc đánh dấu `deprecated`.
6. **Dừng ở checkpoint.** Không tự vượt CHECKPOINT 1 (trả lời câu hỏi) và CHECKPOINT 2 (duyệt backlog) khi chưa có xác nhận của người dùng.
7. Việc kiểm tra tất định (đủ section, ID trùng, cấu trúc Gherkin) do `scripts/validate_fr.py` làm, không dùng phán đoán của LLM.

### Quy tắc nào áp dụng cho agent nào (và áp dụng bằng cách nào)

`✓` = áp dụng. Ô trống = không áp dụng cho agent đó. Cùng một quy tắc có thể có cách làm khác nhau ở từng agent.

| Quy tắc | intake | extractor | gap-hunter | decomposer | fr-writer | critic | consistency | exporter |
|---|---|---|---|---|---|---|---|---|
| 1 Không bịa | ✓ chép nguyên văn | ✓ mọi mục có `src`; suy ra thì `kind: assumption` | ✓ gợi ý không chứa con số tự nghĩ | ✓ mọi BR có `src` | ✓ `[ASSUMPTION]` | ✓ tìm chi tiết bịa | ✓ so với nguồn | |
| 2 Không giải pháp kỹ thuật | | ✓ tên công nghệ là `constraints`, không phải yêu cầu | ✓ không dùng thuật ngữ kỹ thuật trong câu hỏi | ✓ không đưa vào tiêu đề FR | ✓ | ✓ kiểm tra | | |
| 3 Con số cụ thể | | ✓ đánh dấu `vague: true`, không đổi thành số | ✓ biến thành câu hỏi (Loại V: không gợi ý số) | | ✓ số có trong BR hoặc câu trả lời | ✓ | | |
| 4 Giao tiếp qua file | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 5 ID ổn định | ✓ `S-xxx` | ✓ `ACT-/G-/BR-...` | ✓ `Q-xxx` | ✓ `FR-/BR-` (**chỉ agent này cấp mã BR chính thức**) | ✓ không đổi mã | | ✓ kiểm tra trùng | ✓ |
| 6 Dừng ở checkpoint | | | ✓ kết quả là điểm dừng 1 | ✓ kết quả là điểm dừng 2 | | | | |
| 7 Kiểm tra tất định bằng script | | | | | ✓ chạy validator tới khi hết lỗi | ✓ dùng kết quả validator, không tự đếm | ✓ | ✓ từ chối xuất nếu validator lỗi |

Ghi chú:
- Quy tắc 6 do **lệnh `/ba-*`** thực thi (không chạy tiếp khi chưa có người xác nhận), không phải do từng agent.
- **Mã `BR-`:** extractor đề xuất mã trong `model.yaml`. Decomposer giữ nguyên các mã đó và cấp thêm mã mới trong `business_rules` của `backlog.yaml`; đó là sổ chính thức. Writer chỉ dùng mã có trong sổ này.
- Định dạng mẫu của `sources.md` và `model.yaml`: xem thư mục `mau/`.

## Cấu trúc file một lần chạy

```
runs/<run>/
  sources.md       # A1 Intake
  model.yaml       # A2 Extractor
  questions.md     # A3 Gap Hunter
  answers.md       # NGƯỜI điền (CHECKPOINT 1)
  backlog.yaml     # A4 Decomposer (NGƯỜI duyệt - CHECKPOINT 2)
  fr/FR-xxx.md     # A5 FR Writer
  review.md        # A6 Critic
  consistency.md   # A7 Consistency
  export/          # A8 Exporter (jira.csv, traceability.csv, open-questions.md)
```

## Tiết kiệm quota (dùng subscription)

- Agent cơ học (intake, exporter) dùng model nhẹ; agent phán đoán (gap-hunter, critic) dùng model mạnh.
- Agent đọc file đã cô đọng (`model.yaml`) thay vì tài liệu gốc khi có thể.
- Khi chạy lại, bắt đầu từ bước lỗi, không chạy lại cả pipeline.
