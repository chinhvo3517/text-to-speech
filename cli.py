import argparse
from pathlib import Path

from engines import VieNeuEngine


def main() -> None:
    parser = argparse.ArgumentParser(description="Vietnamese TTS CLI (VieNeu-TTS)")
    parser.add_argument("text", nargs="?", help="Văn bản cần đọc")
    parser.add_argument("--voice", default=None, help="Tên giọng đọc (dùng --list-voices để xem)")
    parser.add_argument("--mode", default="v3turbo", choices=["v3turbo", "v3nano"], help="Chế độ model")
    parser.add_argument("--out", default="outputs/sample.wav", help="Đường dẫn file .wav đầu ra")
    parser.add_argument("--list-voices", action="store_true", help="Liệt kê các giọng đọc có sẵn")
    args = parser.parse_args()

    engine = VieNeuEngine(mode=args.mode)

    if args.list_voices:
        print("Danh sách giọng đọc có sẵn:")
        for v in engine.list_voices():
            desc = f" ({v.description})" if v.description and v.description != v.id else ""
            print(f"  - {v.id}{desc}")
        return

    if not args.text:
        parser.error("Vui lòng nhập văn bản cần đọc hoặc dùng --list-voices.")

    out_path = engine.synthesize(text=args.text, output_path=Path(args.out), voice=args.voice)
    print(f"Đã tạo file audio tại: {out_path}")


if __name__ == "__main__":
    main()
