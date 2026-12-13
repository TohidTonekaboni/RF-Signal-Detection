"""Fine-tune YOLO26s on the DeepSig time-frequency bounding boxes."""

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RUNS = ROOT / "runs" / "regression"
DATA = ROOT / "dataset_regression" / "data.yaml"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DATA)
    parser.add_argument("--weights", type=Path, default=ROOT / "yolo26s.pt")
    parser.add_argument("--name", default="yolo26s")
    parser.add_argument("--epochs", type=int, default=50)
    parser.add_argument("--imgsz", type=int, default=320)
    parser.add_argument("--batch", type=int, default=8)
    parser.add_argument("--device", help="Ultralytics device, e.g. cpu, mps or 0")
    parser.add_argument("--workers", type=int, default=0)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    for path in (args.data, args.weights):
        if not path.is_file():
            parser.error(f"Missing file: {path}. Export the dataset notebook first if data is missing.")
    if Path(args.name).name != args.name or args.name in ("", ".", ".."):
        parser.error("--name must be a single run folder name.")

    from ultralytics import YOLO

    model = YOLO(str(args.weights.resolve()), task="detect")
    model.train(
        data=str(args.data.resolve()), project=str(RUNS), name=args.name,
        epochs=args.epochs, imgsz=args.imgsz, batch=args.batch, device=args.device,
        workers=args.workers, seed=args.seed, plots=False,
        # Keep the spectrogram's physical axes, color scale and scene composition.
        mosaic=0, hsv_h=0, hsv_s=0, hsv_v=0, translate=0, scale=0, fliplr=0,
    )
    print(f"Training artifacts: {model.trainer.save_dir}")


if __name__ == "__main__":
    main()
