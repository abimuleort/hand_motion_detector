# ✋ Hand Motion Detector

A real-time hand tracking script built with **OpenCV** and **MediaPipe**. It uses your webcam to detect and draw hand landmarks on up to two hands simultaneously.

---

## 📸 What It Does

Once running, the script opens your camera feed and overlays a landmark skeleton on any detected hands — tracking 21 key points per hand in real time, including fingertips, knuckles, and the wrist.

---

## 🛠️ Technologies

- **Python 3**
- **OpenCV** (`cv2`) — captures and displays the webcam feed
- **MediaPipe** (`mediapipe`) — detects and tracks hand landmarks

---

## ⚙️ Installation

Install the required libraries:

```bash
pip install opencv-python mediapipe
```

---

## ▶️ How to Run

```bash
python script.py
```

Make sure your webcam is connected and accessible. Press **`Q`** to quit.

---

## 🔧 Configuration

These parameters can be adjusted inside `script.py`:

| Parameter | Default | Description |
|---|---|---|
| `max_num_hands` | `2` | Maximum number of hands to detect |
| `min_detection_confidence` | `0.5` | Minimum confidence to detect a hand |
| `min_tracking_confidence` | `0.5` | Minimum confidence to keep tracking |
| `model_complexity` | `0` | `0` = faster, `1` = more accurate |

---

## 📁 Project Structure

```
hand_motion_detector/
├── script.py          # Main script
├── .gitignore
└── pyrightconfig.json # Type checking config (VS Code)
```

---

## 📌 Notes

- The frame is horizontally flipped (`cv2.flip`) so it behaves like a mirror.
- Tested with a standard USB/built-in webcam (`index=0`). If you have multiple cameras, change the index accordingly.
- MediaPipe's `model_complexity=0` is used for better performance on lower-end hardware.
