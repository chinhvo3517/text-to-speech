# Python TTS (VieNeu-TTS)

Dự án Text-to-Speech tiếng Việt chạy local, sử dụng **VieNeu-TTS** (giấy phép **Apache 2.0**, cho phép thương mại hóa).

## Cấu trúc thư mục

- `config.py` — Đọc biến môi trường từ `.env`
- `.env.example` — File mẫu cấu hình biến môi trường (copy thành `.env` khi clone mới)
- `engines/` — Lớp trừu tượng `BaseTTSEngine` và cài đặt `VieNeuEngine` (dễ mở rộng thêm clone giọng ở giai đoạn sau)
- `cli.py` — Script dòng lệnh để tạo file `.wav` nhanh
- `api.py` — Backend REST API (`FastAPI`) sẵn sàng kết nối với app điện thoại hoặc tool tự động
- `dev.bat` — Lệnh chạy nhanh backend chế độ dev (`.\dev`)
- `outputs/` — Thư mục chứa file `.wav` đầu ra

## Cấu hình `.env`

Khi clone repo về máy mới, copy `.env.example` thành `.env`:

```powershell
Copy-Item .env.example .env
```

Các biến chính trong `.env`:
- `APP_HOST`, `APP_PORT`, `APP_RELOAD` — Cấu hình server FastAPI
- `TTS_MODE` (`v3turbo` hoặc `v3nano`), `TTS_DEVICE` (`auto`, `cpu`, `cuda`), `TTS_BACKEND` (`auto`, `onnx`, `torch`)
- `TTS_DEFAULT_VOICE` — Giọng đọc mặc định khi không truyền tham số `voice`
- `HF_HUB_OFFLINE=1` — Bật chế độ offline hoàn toàn (sau khi đã tải model lần đầu) để không kiểm tra mạng mỗi lần chạy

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
