import os
import socket
import humanize
import click
from flask import Flask, redirect, render_template_string, request, url_for
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Thông tin kết nối lấy từ biến môi trường (file .env), không viết cứng trong code
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL") or (
    "mysql+pymysql://{u}:{p}@{h}:3306/{n}".format(
        u=os.getenv("DB_USER", "teamuser"),
        p=os.getenv("DB_PASSWORD", ""),
        h=os.getenv("DB_HOST", "db"),
        n=os.getenv("DB_NAME", "teamdb"),
    )
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    owner = db.Column(db.String(100), nullable=False, default="Chưa ai nhận")


PAGE = """
<!doctype html>
<html lang="vi">
<head>
  <meta charset="utf-8">
  <title>Demo Docker nhóm</title>
  <style>
    body{font-family:system-ui,sans-serif;max-width:720px;margin:40px auto;padding:0 16px;color:#0F2233}
    h1{margin-bottom:4px} .ok{color:#0a7d3c;font-weight:600}
    li{margin:6px 0} form{margin-top:24px;display:flex;gap:8px}
    input{padding:8px;flex:1} button{padding:8px 16px}
    small{color:#5b6f80}
  </style>
</head>
<body>
  <h1>Việc cần làm của nhóm</h1>
  <p class="ok">Kết nối Database: OK</p>
  <small>Container đang chạy app: {{ host }}</small>
<p>Tong so viec: <b>{{ tasks|length }}</b></p>


  <ul>
  {% for t in tasks %}
    <li><b>{{ t.title }}</b> — {{ t.owner }}</li>
  {% endfor %}
  </ul>
  <form method="post" action="{{ url_for('add') }}">
    <input name="title" placeholder="Việc mới..." required>
    <input name="owner" placeholder="Ai làm?">
    <button>Thêm</button>
  </form>
</body>
</html>
"""


@app.route("/")
def index():
    tasks = Task.query.order_by(Task.id).all()
    return render_template_string(PAGE, tasks=tasks, host=socket.gethostname())
@app.route("/info")
def info():
    return "Dung luong mau: " + humanize.naturalsize(3500000)


@app.route("/add", methods=["POST"])
def add():
    title = request.form["title"].strip()
    owner = request.form.get("owner", "").strip() or "Chưa ai nhận"
    if title:
        db.session.add(Task(title=title, owner=owner))
        db.session.commit()
    return redirect(url_for("index"))


@app.cli.command("seed")
def seed():
    """Tạo dữ liệu mẫu."""
    if Task.query.count() == 0:
        db.session.add_all(
            [
                Task(title="Viết Dockerfile", owner="Trưởng nhóm"),
                Task(title="Thử clone và chạy dự án", owner="Thành viên A"),
                Task(title="Thêm chức năng mới", owner="Thành viên B"),
            ]
        )
        db.session.commit()
    click.echo("Đã tạo dữ liệu mẫu.")
