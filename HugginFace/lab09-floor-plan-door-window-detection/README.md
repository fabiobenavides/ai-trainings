# Lab 09 — Detect Doors and Windows in a Floor Plan

Run Digitalpresso's D-FINE-M structure detector on a local image or PDF. You will count predicted doors and windows and compare their bounding boxes with the drawing.

## Setup

Use Python 3.11, Git and Git LFS. From the training repository root, run the following in PowerShell. On macOS or Linux, activate the virtual environment with `source .venv/bin/activate`.

```powershell
cd HugginFace/lab09-floor-plan-door-window-detection
python -m venv .venv
.\.venv\Scripts\Activate.ps1
git clone https://huggingface.co/digitalpresso/floorplan-dfine-str
git -C floorplan-dfine-str lfs install --local
git -C floorplan-dfine-str checkout e117e4def0a57afdb0dfd866935a332699a684c5
git -C floorplan-dfine-str lfs pull
git clone https://github.com/Peterande/D-FINE
git -C D-FINE checkout 956d170
python -m pip install -r requirements.txt
```

The model checkout supplies the weights (about 80 MB), configuration, inference helpers and sample drawing. The second checkout supplies the exact D-FINE implementation those weights expect. Both checkouts stay local during inference. [Model card and inference guide](https://huggingface.co/digitalpresso/floorplan-dfine-str/tree/e117e4def0a57afdb0dfd866935a332699a684c5)

## Run the example

```powershell
python detect_openings.py floorplan-dfine-str/examples/example_01.png
```

The verified CPU run on this 2048 × 2048 example printed `Doors: 77` and `Windows: 33`. These are model predictions.

Replace the example path with a PNG or JPEG of your own. CPU is the default. With a CUDA-enabled PyTorch installation, add `--device cuda:0`. Use `--output-dir results` to select a different destination.

The console prints a separate count for each class. Open `output/annotated.png` to review the boxes, labels and confidence scores. In `output/detections.json`, each entry contains a label, category ID (2 for door, 3 for window), score and `bbox`. The four box values are left, top, width and height in pixels of the original image. An image with no predicted openings produces two zero counts, an empty JSON list and a copy of the drawing.

The detector processes 1920 × 1920 pixel tiles with 25% overlap. It keeps scores above 0.3 and merges duplicate predictions using per-class non-maximum suppression at an IoU threshold of 0.6. The lab then selects doors and windows. Use full-resolution drawings when possible. In the training images, a door typically spans 60–70 pixels. Small symbols and degraded scans can lead to missed openings. [Model card](https://huggingface.co/digitalpresso/floorplan-dfine-str)

## Read a PDF floor plan

Pass a vector or scanned PDF directly. The script renders each page locally at 150 DPI and prints its counts. Each page gets a numbered output folder, such as `output/page-001/`, containing `annotated.png` and `detections.json`. Box coordinates refer to pixels in that page's annotated image.

```powershell
python detect_openings.py "floor-plans.pdf"
python detect_openings.py "floor-plans.pdf" --page 2 --dpi 200 --output-dir level-two
```

Use `--page` to select the sheet containing the floor plan. Raising `--dpi` can help resolve small symbols in vector drawings and increases memory use. For scans, detail depends on the original scan resolution.

## Commercial use and attribution

Digitalpresso releases the weights and inference code under Apache 2.0, which permits commercial use. When redistributing, include the license, preserve applicable copyright and attribution notices (including the model's NOTICE), and identify any files you modified. Upstream D-FINE also uses Apache 2.0. [Model license](https://huggingface.co/digitalpresso/floorplan-dfine-str/blob/main/LICENSE) · [Attribution notices](https://huggingface.co/digitalpresso/floorplan-dfine-str/blob/main/NOTICE) · [Apache 2.0 redistribution terms](https://www.apache.org/licenses/LICENSE-2.0#redistribution)

The example drawing comes from Swiss Dwellings v3.0.0 by Standfest et al. (Archilyse AG), rasterized by Digitalpresso. When sharing the example or its annotated version, credit the creators, link CC BY 4.0 and identify the changes, including the added detection overlay. SYNBUILD-3D and Floorplan Synthetic 2500 also use CC BY 4.0. AI-Hub dataset 71465 has separate terms. For your own drawings, check that you have the rights needed for the intended use. [Swiss Dwellings](https://doi.org/10.5281/zenodo.7788422) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [Training data and terms](https://huggingface.co/digitalpresso/floorplan-dfine-str#training-data)
