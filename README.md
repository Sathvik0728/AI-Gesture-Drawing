# GestureDraw-AI

AI-powered virtual drawing application using MediaPipe hand tracking and OpenCV. Draw in the air using hand gestures with real-time color switching and gesture controls.

---

## Features

- Real-time hand tracking
- Air drawing using finger gestures
- Dynamic color switching
- Clear canvas gesture
- AI-powered computer vision
- Webcam-based interaction
- Smooth drawing experience

---

## Tech Stack

- Python
- OpenCV
- MediaPipe
- NumPy
- Computer Vision

---

## Project Demo

### Gestures

| Gesture | Action |
|---|---|
| Index Finger Up | Draw |
| Thumb + Index Close | Clear Screen |
| Thumb + Pinky Close | Change Color |

---

## Installation

### Clone Repository

```bash
git clone https://github.com/Sathvik0728/AI-Gesture-Drawing
cd GestureDraw-AI
```

---

### Create Virtual Environment

```bash
python -m venv venv
```

Activate environment:

#### Windows

```bash
venv\Scripts\activate
```

#### Mac/Linux

```bash
source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Download MediaPipe Model

Download the hand landmark model:

https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task

Place the downloaded file inside the project folder.

---

## Run Project

```bash
python gesture_drawing.py
```

---

## Project Structure

```plaintext
GestureDraw-AI/
│
├── gesture_drawing.py
├── requirements.txt
├── hand_landmarker.task
├── README.md
└── .gitignore
```

---

## Controls

- Press `Q` to Quit

---

## Future Improvements

- Multiple brush sizes
- More color options
- Save drawing feature
- Gesture-based undo/redo
- Virtual whiteboard mode

---

## Author

Banda Sathvik

---

## License

This project is open-source and available under the MIT License.