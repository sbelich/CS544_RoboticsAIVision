# Project Step 4: Training YOLO

A custom YOLO26n object detector trained on our own labeled dataset with three classes: human, car and semi.

## Training setup
- Model: YOLO26n, fine-tuned from the pretrained `yolo26n.pt`
- Dataset: 1,059 training images and 338 validation images (see `data.yaml`)
- 50 epochs at image size 640 on an NVIDIA GB10 GPU (5.5 minutes)

```
yolo detect train data=data.yaml model=yolo26n.pt epochs=50 imgsz=640 name=step4_training
```

## Results (best.pt on the validation set)

| Class | Images | Instances | Precision | Recall | mAP50 | mAP50-95 |
|---|---|---|---|---|---|---|
| all | 338 | 307 | 0.804 | 0.641 | 0.740 | 0.603 |
| human | 40 | 51 | 0.749 | 0.608 | 0.697 | 0.500 |
| car | 40 | 54 | 0.837 | 0.476 | 0.642 | 0.550 |
| semi | 166 | 202 | 0.825 | 0.840 | 0.881 | 0.760 |

Training and validation losses decreased steadily over the 50 epochs. Semi was detected best. Car had the lowest recall, likely because semis make up about two-thirds of the labeled objects.

![Training run](training_screenshot.png)
![Training curves](results.png)
![Confusion matrix](confusion_matrix.png)

## Files
- `data.yaml`: dataset configuration
- `args.yaml`: all training settings
- `weights/best.pt`: trained model
- `results.png`, `results.csv`: losses and metrics per epoch
- `confusion_matrix*.png`, `Box*_curve.png`: evaluation charts
