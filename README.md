# Bộ công cụ multi-agent cho BA (bản học viên)

Pipeline biến yêu cầu thô (email, biên bản họp, chat) thành ticket Functional Requirement và file Jira CSV,
chạy bằng **Claude Code với tài khoản subscription** (không cần API key).

## Bạn có gì, và bạn phải tự làm gì
| Có sẵn | Bạn tự viết (theo module) |
|---|---|
| `CLAUDE.md`, hook, 5 slash command | 8 agent trong `.claude/agents/` (hiện là bộ khung): intake, extractor (M3), gap-hunter (M4), decomposer (M5), fr-writer (M6), critic, consistency (M7), exporter (M8) |
| Skill `fr-standard`: template, rubric, glossary, ví dụ tốt/xấu | Tùy chỉnh template/rubric/glossary theo tổ chức của bạn (M2) |
| `scripts/validate_fr.py`, `scripts/export_jira.py` | Một kiểm tra mới cho validator (M7) |
| 4 bộ đầu vào ở `inputs/` | Một yêu cầu thật **đã ẩn danh** làm capstone |
| Thư mục `mau/`: mẫu **định dạng** `sources.md` và `model.yaml` trên một tình huống riêng, và bảng "quy tắc nào cho agent nào" trong `CLAUDE.md` | Nội dung cho case của bạn (đừng chép nội dung mẫu) |

Đề bài và tiêu chí chấm: [bai-tap.md](bai-tap.md). Cách dùng tool: [docs/huong-dan-su-dung.md](docs/huong-dan-su-dung.md).

## Bắt đầu
1. Cài Claude Code, `/login` bằng tài khoản subscription. **Không** đặt `ANTHROPIC_API_KEY`.
2. Mở thư mục này trong Claude Code. Làm Module 0.
3. Mỗi lần sửa file trong `.claude/agents/`, **khởi động lại phiên** rồi mới chạy lại.

## Quy tắc
- Chỉ dùng dữ liệu mẫu hoặc dữ liệu đã ẩn danh.
- Đáp án trong `answers.md` của bạn là quyết định thật của người có thẩm quyền, hoặc phải ghi rõ là **giả định để test**.
- Quota subscription có hạn: ưu tiên chạy 1-2 ticket, không chạy cả backlog.
- Một số ví dụ trong hướng dẫn nhắc `runs/refund-case1`: thư mục đó **không có** trong bản học viên, hãy dùng tên run của bạn.
