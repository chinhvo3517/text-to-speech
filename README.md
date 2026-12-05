# Python TTS (VieNeu-TTS)

Dự án Text-to-Speech tiếng Việt chạy local, sử dụng **VieNeu-TTS** (giấy phép **Apache 2.0**, cho phép thương mại hóa).

## Cấu trúc thư mục

- `engines/` — Lớp trừu tượng `BaseTTSEngine` và cài đặt `VieNeuEngine` (dễ mở rộng thêm clone giọng ở giai đoạn sau)
- `cli.py` — Script dòng lệnh để tạo file `.wav` nhanh
- `api.py` — Backend REST API (`FastAPI`) sẵn sàng kết nối với app điện thoại hoặc tool tự động
- `outputs/` — Thư mục chứa file `.wav` đầu ra

## Cách sử dụng

Kích hoạt môi trường ảo (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

### 1. Chạy qua dòng lệnh (CLI)

Xem danh sách giọng đọc có sẵn:

```powershell
python cli.py --list-voices
```

Tạo file âm thanh tiếng Việt:

```powershell
python cli.py "Xin chào các bạn, hôm nay mình sẽ review một sản phẩm cực kỳ thú vị!" --out outputs/tiktok_test.wav
```

### 2. Chạy Backend API (FastAPI)

Chạy nhanh chế độ dev (tự reload khi sửa code, giống `npm run dev`):

```powershell
.\dev
```
*(Hoặc double-click vào file `dev.bat`).*

Mở trình duyệt vào `http://127.0.0.1:8000/docs` để test trực tiếp giao diện Swagger (`GET /voices`, `POST /tts`).
