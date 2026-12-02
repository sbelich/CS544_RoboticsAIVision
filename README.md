# CS544_RoboticsAIVision
Class project for CCSU Class CS544 for MS In AI
Raspberry Pi exact commands to **capture a camera image and run YOLO inference against it**.

Used `v4l2-ctl` to capture the picture and Ultralytics YOLO to analyze it.

### **1. Capture a picture from your Raspberry Pi camera**

```
timeout 20s v4l2-ctl -d /dev/video0 --set-fmt-video=width=640,height=480,pixelformat=MJPG --stream-mmap --stream-skip=10 --stream-count=1 --stream-to=camera_test.jpg
```

It captures one JPEG image at 640 × 480 pixels from `/dev/video0`, skipping the first 10 frames.

### **2. Run inference on the captured picture**

```
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 180s yolo predict model=yolo26n.pt source=camera_test.jpg device=cpu imgsz=320 save=True
```

This runs YOLO on your captured image using the Raspberry Pi CPU.

The annotated image was saved under:

```
~/YOLO-Vision/runs/detect/predict-2/camera_test.jpg
```

## **Other useful discoveries**

Camera-capture command, which skipped 60 frames and used a second filename:

```
timeout 20s v4l2-ctl -d /dev/video0 --set-fmt-video=width=640,height=480,pixelformat=MJPG --stream-mmap --stream-skip=60 --stream-count=1 --stream-to=camera_test_v2.jpg && ristretto camera_test_v2.jpg
```

```
/home/robots/test_yolo.py
```

### **Next — Identify the inference report script**

Run these two commands on your Raspberry Pi:

**Command 1 — Examine the original script:**

```
cat ~/test_yolo.py
```

**Command 2 — Examine the custom inference script:**

```
cat ~/YOLO-Vision/custom_model/test_yolo_out.py
```

Neither requires `sudo` or installs anything.

**One important distinction:** The original command uses the pretrained `yolo26n.pt` model, not your custom-trained `best.pt`. Once we inspect these scripts, we can identify which one uses your trained **Human / Car / Semi** model and produces the inference report you need.
