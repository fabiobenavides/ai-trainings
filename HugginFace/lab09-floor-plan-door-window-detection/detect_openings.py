"""Count doors and windows in a raster floor plan."""

import argparse
import json
import sys
from collections import Counter
from pathlib import Path


LAB_DIR = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path, help="Floor plan image (for example, a PNG)")
    parser.add_argument("--output-dir", type=Path, default=Path("output"))
    parser.add_argument("--device", default="cpu", help="PyTorch device, e.g. cpu or cuda:0")
    parser.add_argument("--model-dir", type=Path, default=LAB_DIR / "floorplan-dfine-str")
    parser.add_argument("--dfine-root", type=Path, default=LAB_DIR / "D-FINE")
    args = parser.parse_args()
    if not args.image.is_file():
        parser.error(f"Image file does not exist: {args.image}")

    model_dir = args.model_dir.resolve()
    dfine_root = args.dfine_root.resolve()
    for path in (
        model_dir / "inference/infer.py",
        model_dir / "config.json",
        model_dir / "config.yml",
        model_dir / "model.safetensors",
        dfine_root / "src/core/__init__.py",
    ):
        if not path.is_file():
            parser.error(f"Missing {path}. Follow the setup steps in README.md.")

    json_path = args.output_dir / "detections.json"
    image_path = args.output_dir / "annotated.png"
    if args.image.resolve() in (json_path.resolve(), image_path.resolve()):
        parser.error("Choose another output directory to preserve the input image.")

    # Import the inference helpers from the model checkout pinned in the README.
    sys.path.insert(0, str(model_dir / "inference"))
    from infer import detect, draw_viz, load_model
    from PIL import Image

    with Image.open(args.image) as source:
        image = source.convert("RGB")
    config = json.loads((model_dir / "config.json").read_text(encoding="utf-8"))
    model = load_model(dfine_root, model_dir, args.device)
    detections = detect(model, image, config, args.device, batch_size=1)
    openings = [item for item in detections if item["label"] in ("door", "window")]

    args.output_dir.mkdir(parents=True, exist_ok=True)
    draw_viz(image, openings, image_path)
    json_path.write_text(json.dumps(openings, indent=2) + "\n", encoding="utf-8")
    counts = Counter(item["label"] for item in openings)
    print(f"Doors: {counts['door']}")
    print(f"Windows: {counts['window']}")
    print(f"Saved {json_path} and {image_path}")


if __name__ == "__main__":
    main()
