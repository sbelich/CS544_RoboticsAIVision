
#!/home/robots/yolo-env/bin/python

import os
import sys

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["YOLO_VERBOSE"] = "False"

from pathlib import Path
from collections import Counter

import torch
from ultralytics import YOLO

torch.set_num_threads(1)

MODEL = Path.home() / "YOLO-Vision/custom_model/best.pt"

VAL = Path(
    "/mnt/ubuntu-repo/yolo_dataset/"
    "YoloFolderSystem/images/val"
)

if len(sys.argv) < 2:
    sys.exit("Usage: test_yolo_out.py image.jpg [image2.jpg ...]")

model = YOLO(str(MODEL), verbose=False)

for filename in sys.argv[1:]:

    image = Path(filename).expanduser()

    if not image.is_file():
        image = VAL / filename

    if not image.is_file():
        print(f"File not found: {filename}", file=sys.stderr)
        continue

    result = model.predict(
        source=str(image),
        device="cpu",
        imgsz=640,
        conf=0.25,
        verbose=False,
        save=False,
        show=False
    )[0]

    counts = Counter(
        model.names[int(box.cls.item())]
        for box in result.boxes
    )

    print(
        f"{image.name}: "
        f"car={counts['car']}, "
        f"person={counts['human']}, "
        f"semi={counts['semi']}"
    )

