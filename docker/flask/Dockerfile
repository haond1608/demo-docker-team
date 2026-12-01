FROM python:3.12-slim

WORKDIR /app

# Cài thư viện trước để Docker tận dụng cache khi chỉ sửa code
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV FLASK_APP=app.py
EXPOSE 5000

# --reload: sửa code là app tự tải lại (dùng cho môi trường phát triển)
CMD ["gunicorn", "--reload", "-b", "0.0.0.0:5000", "app:app"]
