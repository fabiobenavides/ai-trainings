"""Count doors and windows in a floor plan image or PDF."""

import argparse
import json
import sys
from collections import Counter
from contextlib import closing
from pathlib import Path


LAB_DIR = Path(__file__).resolve().parent


def read_pages(path, dpi, page_number):
    from PIL import Image

    if path.suffix.lower() != ".pdf":
        with Image.open(path) as source:
            yield None, source.convert("RGB")
        return

    import pypdfium2 as pdfium

    try:
        document = pdfium.PdfDocument(path)
    except pdfium.PdfiumError as exc:
        raise SystemExit(f"Could not open PDF {path}: {exc}") from exc
    with closing(document):
        if page_number is not None and not 1 <= page_number <= len(document):
            raise SystemExit(f"Choose a page between 1 and {len(document)}.")
        numbers = [page_number] if page_number is not None else range(1, len(document) + 1)
        for number in numbers:
            with closing(document[number - 1]) as page:
                with closing(page.render(scale=dpi / 72)) as bitmap:
                    image = bitmap.to_pil().convert("RGB")
            yield number, image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path, help="Floor plan image or PDF")
    parser.add_argument("--page", type=int, help="Process one PDF page (numbered from 1)")
    parser.add_argument("--dpi", type=int, default=150, help="PDF rendering resolution (default: 150)")
    parser.add_argument("--output-dir", type=Path, default=Path("output"))
    parser.add_argument("--device", default="cpu", help="PyTorch device, e.g. cpu or cuda:0")
    parser.add_argument("--model-dir", type=Path, default=LAB_DIR / "floorplan-dfine-str")
    parser.add_argument("--dfine-root", type=Path, default=LAB_DIR / "D-FINE")
    args = parser.parse_args()
    if not args.image.is_file():
        parser.error(f"Input file does not exist: {args.image}")
    if args.dpi <= 0:
        parser.error("--dpi must be positive.")
    if args.page is not None and args.image.suffix.lower() != ".pdf":
        parser.error("--page requires a PDF input.")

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

    # Import the inference helpers from the model checkout pinned in the README.
    sys.path.insert(0, str(model_dir / "inference"))
    from infer import detect, draw_viz, load_model

    config = json.loads((model_dir / "config.json").read_text(encoding="utf-8"))
    model = load_model(dfine_root, model_dir, args.device)
    for number, image in read_pages(args.image, args.dpi, args.page):
        output_dir = args.output_dir
        if number is not None:
            print(f"Page {number}")
            output_dir = output_dir / f"page-{number:03d}"
        image_path = output_dir / "annotated.png"
        json_path = output_dir / "detections.json"
        if args.image.resolve() in (json_path.resolve(), image_path.resolve()):
            parser.error("Choose another output directory to preserve the input file.")
        detections = detect(model, image, config, args.device, batch_size=1)
        openings = [item for item in detections if item["label"] in ("door", "window")]
        output_dir.mkdir(parents=True, exist_ok=True)
        draw_viz(image, openings, image_path)
        json_path.write_text(json.dumps(openings, indent=2) + "\n", encoding="utf-8")
        counts = Counter(item["label"] for item in openings)
        print(f"Doors: {counts['door']}")
        print(f"Windows: {counts['window']}")
        print(f"Saved {json_path} and {image_path}")


if __name__ == "__main__":
    main()
