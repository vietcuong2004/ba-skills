# Cài bộ skill BA

Khi người dùng nhắn “Cài skill https://github.com/vietcuong2004/ba-skills.git cho Claude vào dự án này” hoặc yêu cầu tương đương, xác định nguồn từ URL, agent được nêu và thư mục gốc của dự án đang mở. Nếu có URL, tải repo nguồn vào một thư mục tạm bằng `git clone --depth 1`. Nếu người dùng nói “bộ skill này” trong repo ba-skills, dùng bản cục bộ làm nguồn.

Chạy `python "<bản tải về>/scripts/install-skills.py" --agent <claude|codex|antigravity> --target "<thư mục gốc dự án đích>"`. Claude dùng `.claude/skills/`. Codex và Antigravity cùng dùng `.agents/skills/`. Nếu yêu cầu cài cả ba, chạy một lần với `claude` và một lần với `codex`.

Báo đường dẫn cài đặt và số skill đã cài. Nếu script báo có bản đã chỉnh sửa ở dự án đích, giữ các bản đó và báo file trùng cho người dùng quyết định trước khi dùng `--replace`.
