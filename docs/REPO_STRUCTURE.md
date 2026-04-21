# Repository Structure

Tài liệu này mô tả cấu trúc thư mục chuẩn của dự án và quy tắc đặt tên file. **Mọi thành viên phải tuân theo** để đảm bảo sự nhất quán khi merge code.

```
A20-App-007/
├── docs/                        # Tài liệu dự án (bạn đang đọc file này)
│   ├── PRD.md                   # Product Requirements Document
│   ├── REPO_STRUCTURE.md        # File này
│   ├── GIT_WORKFLOW.md          # Quy trình Git & branching
│   ├── PROMPT_GUIDE.md          # Hướng dẫn viết và quản lý Prompt AI
│   └── DATA_DICTIONARY.md       # Mô tả các trường dữ liệu LMS/SIS
│
├── frontend/                    # [MỚI] Giao diện người dùng (Next.js/React)
│
├── src/                         # Toàn bộ source code của ứng dụng
│   ├── agents/                  # Các node & logic LangGraph
│   ├── api/                     # Backend API (FastAPI)
│   ├── prompts/                 # Prompt templates (versioned)
│   ├── tools/                   # Custom tools cho Agent
│   ├── etl/                     # Scripts xử lý & nạp dữ liệu (CSV parsers)
│   ├── telemetry/               # Logging & tracking
│   └── agent.py                 # Điểm khởi động chính của AI Agent
│
├── data/                        # Database local (KHÔNG commit file .duckdb lên git)
├── tests/                       # Unit & integration tests
├── scripts/                     # Scripts vận hành (CI/CD, hooks)
├── .env.example                 # Template biến môi trường
├── pyproject.toml               # Cấu hình dự án (dùng uv)
├── AGENTS.md                    # Quy tắc bắt buộc khi dùng AI agents
├── GEMINI.md                    # Hướng dẫn cho AI agents
├── JOURNAL.md                   # Nhật ký hàng tuần
└── WORKLOG.md                   # Ghi chép quyết định kỹ thuật
```

## Quy tắc đặt tên file

| Loại file | Convention | Ví dụ |
| :--- | :--- | :--- |
| Python module | `snake_case.py` | `risk_engine.py` |
| Tài liệu | `UPPER_CASE.md` | `REPO_STRUCTURE.md` |
| Prompt template | `system.txt` hoặc `task.txt` | `system.txt` |
| Test file | `test_<tên_module>.py` | `test_agent_graph.py` |

## Quy tắc đặt tên thư mục

*   Luôn dùng **chữ thường** và **dấu gạch dưới** (`snake_case`).
*   Các thư mục mới trong `src/` phải có file `__init__.py`.

## Những gì KHÔNG được commit

Xem file `.gitignore` để biết danh sách đầy đủ. Các mục quan trọng nhất:
*   File `.env` (chứa API keys thật)
*   Thư mục `.ai-log/` (được push tự động bởi git hook riêng)
*   File `*.duckdb` (database file nhị phân, quá lớn và thường xuyên thay đổi)
*   Thư mục `__pycache__/` và `.venv/`
