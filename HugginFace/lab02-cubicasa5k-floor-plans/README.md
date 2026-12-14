# Lab 02 · Load CubiCasa5K Floor Plans

Use the Hugging Face `datasets` library to load the CubiCasa5K training split. In this version, the split is named `train` and contains 4,228 residential floor plans with COCO annotations. [Dataset card](https://huggingface.co/datasets/phungpx/cubicassa5k-coco)

From this directory, install the dependency and run the example with an internet connection.

```powershell
python -m pip install -r requirements.txt
python cargar_planos.py
```

The script uses `streaming=True` to read the first floor plan without downloading the entire split. It prints the file name, image dimensions in pixels, and annotation count. Each annotation identifies a feature such as a door, wall, or window.
