# Face Recognition and Detection

A simple Python project that detects faces with OpenCV's Haar Cascade classifier and recognizes trained faces using the LBPH face recognizer.

The project contains two main scripts:

- `train.py` scans the `dataset/` folder, detects faces in each image, trains an LBPH model, and saves `trainer.yml` plus `labels.txt`.
- `main.py` opens the webcam, detects faces in real time, predicts the matching label, and displays the result on screen.

## Project Structure

```text
.
+-- dataset/
|   +-- iron man/
|   +-- prabhas/
|   +-- spider man/
|   +-- thor/
+-- labels.txt
+-- main.py
+-- train.py
+-- trainer.yml
+-- prabhas3.jpg
```

Each folder inside `dataset/` represents one person/class. The folder name is used as the label shown during recognition.

## Requirements

- Python 3.8 or newer
- A working webcam
- OpenCV with contrib modules
- NumPy

Install the required packages:

```bash
pip install opencv-contrib-python numpy
```

`opencv-contrib-python` is required because the LBPH recognizer is available through `cv2.face`.

## How To Use

### 1. Prepare the dataset

Add clear face images inside separate folders under `dataset/`.

Example:

```text
dataset/
+-- person_one/
|   +-- image1.jpg
|   +-- image2.jpg
+-- person_two/
    +-- image1.jpg
    +-- image2.jpg
```

For best results:

- Use multiple images per person.
- Use clear, front-facing photos.
- Avoid very dark, blurry, or heavily covered faces.
- Keep only one main face in each training image when possible.

### 2. Train the model

Run:

```bash
python train.py
```

This creates or updates:

- `trainer.yml` - the trained LBPH face recognition model
- `labels.txt` - the numeric label-to-name mapping

### 3. Run face recognition

Run:

```bash
python main.py
```

The webcam window will open and show detected faces with predicted names and confidence scores.

Press `Q` to exit.

## Recognition Confidence

In `main.py`, predictions with confidence below `75` are treated as recognized. Predictions above that threshold are shown as `Unknown`.

You can tune this value here:

```python
if confidence < 75:
```

A lower threshold is stricter. A higher threshold is more permissive.

## Troubleshooting

### `AttributeError: module 'cv2' has no attribute 'face'`

Install the contrib version of OpenCV:

```bash
pip uninstall opencv-python
pip install opencv-contrib-python
```

### `trainer.yml not found`

Train the model first:

```bash
python train.py
```

### `No faces found`

The face detector could not find usable faces in the dataset images. Try clearer images with front-facing faces and better lighting.

### Camera not opening

Make sure another app is not using the webcam. If your computer has multiple cameras, change this line in `main.py`:

```python
camera = cv2.VideoCapture(0)
```

Try `1` or `2` instead of `0`.

## Notes

- `trainer.yml` and `labels.txt` are generated files. Re-run `train.py` whenever you add or remove dataset images.
- This project is intended for learning and local experimentation.
- Face recognition accuracy depends heavily on dataset quality, lighting, camera angle, and the number of training images.
