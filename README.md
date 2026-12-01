# Demo: Docker cho làm việc nhóm (Flask + Nginx + MySQL)

## Chạy dự án (thành viên mới)
```bash
git clone <link-repo> && cd demo-docker-team
cp .env.example .env            # rồi mở .env đổi mật khẩu
docker compose up -d --build
docker compose exec app flask db upgrade   # tạo bảng (migration)
docker compose exec app flask seed         # dữ liệu mẫu
```
Mở http://localhost:8080

## Lệnh hay dùng
| Việc | Lệnh |
|---|---|
| Xem trạng thái | `docker compose ps` |
| Xem log | `docker compose logs -f app` |
| Dừng | `docker compose down` |
| Dừng + xóa dữ liệu DB | `docker compose down -v` |
| Sửa code | Lưu file là xong (gunicorn --reload) |
| Sửa requirements.txt / Dockerfile | `docker compose up -d --build` |
| Sửa .env / docker-compose.yml | `docker compose up -d` |
| Sửa nginx/default.conf | `docker compose restart web` |
