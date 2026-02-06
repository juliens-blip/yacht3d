import argparse
from pathlib import Path

import cv2


def extract(video_path: Path, out_dir: Path, every_n: int) -> int:
    out_dir.mkdir(parents=True, exist_ok=True)
    cap = cv2.VideoCapture(str(video_path))
    if not cap.isOpened():
        raise RuntimeError(f"Failed to open video: {video_path}")
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    idx = 0
    saved = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        if idx % every_n == 0:
            filename = out_dir / f"frame_{saved:05d}.jpg"
            cv2.imwrite(str(filename), frame)
            saved += 1
        idx += 1
    cap.release()
    print(f"Frames extracted: {saved} / {total}")
    return saved


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("video", type=Path)
    parser.add_argument("out_dir", type=Path)
    parser.add_argument("--every", type=int, default=10)
    args = parser.parse_args()

    extract(args.video, args.out_dir, args.every)


if __name__ == "__main__":
    main()
