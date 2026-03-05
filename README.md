# 🎮 Hand Gesture Game Controller — Subway Surfers

> Control **Subway Surfers** using only your hand gestures via your webcam — no keyboard, no joystick, just your hands.

Instead of using a traditional keyboard or joystick, this controller lets you play games just by moving your hands. Built with Python, OpenCV, MediaPipe, and PyAutoGUI, it uses real-time hand landmark detection to map finger poses to game inputs — opening up a new dimension of accessibility and interactivity in gaming.

---

## ✨ Key Features

- 🎥 Detects real-time hand gestures via webcam
- ⚡ Smooth, responsive controls with gesture buffering to avoid accidental triggers
- ♿ Accessible alternative to traditional game controllers
- 🔌 Can be adapted for **any PC game or application**
- 📡 Streams annotated hand-overlay feed via virtual camera

---

## 🕹️ Gesture Controls

| Gesture | Action in Game |
|---|---|
| ☝️ Index finger only | Move **Left** |
| ✌️ Index + Middle fingers | Move **Right** |
| 🖐️ Open Palm (all 5 fingers) | **Jump** |
| 4️⃣ Four fingers extended | **Slide** |
| 3️⃣ Three fingers extended | **Hoverboard** |

> Gestures are confirmed only when the same gesture appears in **3 out of the last 5 frames**, preventing accidental triggers.

---

## 🗂️ Project Structure

```
subway-surfers-gesture-controller/
│
├── controller.py          # Main script
├── requirements.txt       # Python dependencies
└── README.md
```

---

## 🛠️ Tech Stack

| Library | Role |
|---|---|
| [OpenCV](https://opencv.org/) | Computer vision — webcam capture & frame rendering |
| [MediaPipe](https://mediapipe.dev/) | Hand tracking — 21-point landmark detection |
| [PyAutoGUI](https://pyautogui.readthedocs.io/) | Simulates keyboard/mouse events |
| [pyvirtualcam](https://github.com/letmaik/pyvirtualcam) | Streams annotated frames to a virtual camera |

---

## ⚙️ Requirements

- Python 3.8+
- A working webcam
- Subway Surfers running in the foreground (browser or emulator)

### Install dependencies

```bash
pip install -r requirements.txt
```

**`requirements.txt`:**
```
opencv-python
mediapipe
pyautogui
pyvirtualcam
```

> **Note:** `pyvirtualcam` may require additional system setup depending on your OS. See [pyvirtualcam docs](https://github.com/letmaik/pyvirtualcam) for platform-specific instructions.

---

## 🚀 Running the Controller

1. Open **Subway Surfers** in your browser or emulator and make sure the game window is focused.
2. Run the script:

```bash
python controller.py
```

3. A window labelled `Gesture Controller` will open showing your webcam feed with hand landmarks drawn.
4. Press **`Q`** to quit.

---

## 🔧 Configuration

You can tweak these constants at the top of `controller.py`:

| Parameter | Default | Description |
|---|---|---|
| `cooldown` | `0.2s` | Minimum time between repeated key presses |
| `gesture_buffer maxlen` | `5` | Number of frames used for smoothing |
| Confidence threshold | `0.22` | Distance from wrist used to judge if a finger is extended |
| `max_num_hands` | `1` | Number of hands tracked (keep at 1 for performance) |

---

## 🐛 Troubleshooting

**Gestures not registering?**
- Make sure your hand is well-lit and clearly visible to the camera.
- Try adjusting the distance threshold in `detect_gesture()`.

**PyAutoGUI not controlling the game?**
- The game window must be **in focus**. Click on the game before holding your hand up.
- On macOS, grant Accessibility permissions to your terminal.

**Virtual camera not found?**
- On Linux, install `v4l2loopback`. On Windows, install OBS Virtual Camera. See [pyvirtualcam setup](https://github.com/letmaik/pyvirtualcam#supported-virtual-cameras).

---

## 💡 What I Learned

This project was a deep dive into **computer vision**, **gesture recognition**, and **human-computer interaction**. It highlighted how machine learning tools like MediaPipe can be combined with simple Python libraries to build intuitive, accessible interfaces — and how the same approach can be extended far beyond gaming into real-world assistive technology.

---

## 📄 License

MIT License — free to use, modify, and distribute.
