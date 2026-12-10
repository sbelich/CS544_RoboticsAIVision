# Raspberry Pi YOLO Vision — Playground

This folder contains Raspberry Pi camera experiments for capturing images, running YOLO object detection, and saving annotated results with **bounding boxes, class labels, and confidence scores**.

## 1. Single-image detection: `look`

The `look` command simplifies taking a picture and running object detection in one step.

```bash
look picturex
```

- **Do not add `.jpg`** to the name: `look` handles the image extension.
- Captures **one picture** as `picturex.jpg`.
- Processes that image using YOLO object detection.
- Saves the annotated result as **`picturex_found.jpg`**, showing the detected objects with bounding boxes, labels, and confidence scores.

For example, `look pic2` produces `pic2.jpg` and `pic2_found.jpg`.

## 2. Publish/subscribe image-processing workflow: `pub` and `sub`

A separate publish/subscribe (pub/sub) workflow was also set up to capture and process a sequence of images.

Open **two terminal windows** in the configured Raspberry Pi environment.

**Terminal 1 — Start the subscriber:**

```bash
sub
```

**Terminal 2 — Publish ten images:**

```bash
pub 10
```

The publisher captures **10 images, approximately one second apart**. The workflow uses these folders:

```text
playground/
├── inbox/    # Newly published images
├── outbox/   # Images copied and processed with detection results
└── done/     # Images moved/copied here after processing is complete
```

The publisher places captured images in **`inbox/`**. The subscriber processes the incoming images, creating processed output in **`outbox/`**; after processing, images are copied to **`done/`**.

## 3. Presentation notes

The **`look` script was the workflow demonstrated during the class presentation**. It made the demonstration straightforward: capture one image, run object detection, and view the result with bounding boxes, class labels, and confidence scores.

The **`pub`/`sub` system was developed at home**, but there was not enough time to demonstrate it during the presentation. The class-provided images were **not used** for this home-developed workflow.

## 4. Notes

- The commands above assume the scripts are available as executable commands in the configured Raspberry Pi environment.
- Detection labels and confidence scores depend on the YOLO model being used.
- The `*_found.jpg` files are the annotated results; the original `.jpg` files are the captured images.
