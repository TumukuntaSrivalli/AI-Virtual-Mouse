# 🖱️ AI Virtual Mouse with Hand Gestures & Voice Control

## 📌 Overview

AI Virtual Mouse is a computer vision application that enables users to control their computer using **hand gestures** and **voice commands**. The project combines real-time hand tracking with speech recognition to create a touch-free human-computer interaction system.

The application uses a webcam to detect hand landmarks with MediaPipe and OpenCV, while Whisper AI enables multilingual voice commands. Users can move the mouse, click, drag, scroll, and execute mouse actions without touching a physical mouse.

---

# ✨ Features

### 🖐 Gesture Control

* Real-time hand detection
* 21 hand landmark tracking
* Cursor movement using index finger
* Left click
* Right click
* Double click
* Drag and Drop
* Smooth cursor movement
* Scrolling using gestures

### 🎤 Voice Control

* Whisper AI integration
* Offline speech recognition
* Multilingual command support
* Voice-based clicking
* Voice-based scrolling

### 🎨 User Interface

* Live webcam feed
* FPS counter
* Gesture status display
* Hand landmark visualization

---

# 🛠️ Technologies Used

| Technology     | Purpose                           |
| -------------- | --------------------------------- |
| Python         | Programming Language              |
| OpenCV         | Webcam Capture & Image Processing |
| MediaPipe      | Hand Landmark Detection           |
| NumPy          | Numerical Computation             |
| PyAutoGUI      | Mouse Automation                  |
| Faster-Whisper | Offline Voice Recognition         |
| SoundDevice    | Audio Capture                     |
| ScreenInfo     | Screen Resolution Detection       |

---

# 📁 Project Structure

```text
AI-Virtual-Mouse/
│
├── app.py
├── requirements.txt
├── README.md
│
├── src/
│   ├── __init__.py
│   ├── camera.py
│   ├── fps.py
│   ├── hand_detector.py
│   ├── mouse_controller.py
│   ├── gesture_recognition.py
│   ├── whisper_voice.py
│   ├── multilang_commands.py
│   ├── utils.py
│   └── logger.py
│
├── assets/
├── demo/
├── screenshots/
└── docs/
```

---

# 🚀 Installation

# Installation & Setup

## 1. Clone the Repository

```bash
git clone <your-github-repository-url>
cd AI-Virtual-Mouse
```

## 2. Create a Virtual Environment

```bash
python -m venv .venv
```

## 3. Activate the Virtual Environment

### Windows (PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

### Windows (Command Prompt)

```cmd
.venv\Scripts\activate.bat
```

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## 5. Verify MediaPipe Installation

```bash
python -c "import mediapipe as mp; print(mp.__version__); print(hasattr(mp,'solutions'))"
```

Expected output:

```text
0.10.21
True
```

> **Note:** This project uses **MediaPipe 0.10.21** because newer versions (such as 0.10.35) may not include the `mp.solutions` API required by this project.

## 6. Run the Application

```bash
python app.py
```

## Requirements

* Python 3.12.x
* Webcam
* Windows 10/11

## Troubleshooting

If you encounter a MediaPipe error such as:

```text
AttributeError: module 'mediapipe' has no attribute 'solutions'
```

Run:

```bash
pip uninstall mediapipe -y
pip install mediapipe==0.10.21
```

Then start the application again:

```bash
python app.py
```


# 🎮 Controls

| Gesture / Command     | Action      |
| --------------------- | ----------- |
| Move Index Finger     | Move Cursor |
| Index + Middle Finger | Left Click  |
| Thumb + Index Finger  | Right Click |
| Thumb + Pinky         | Drag        |
| Index Scroll Gesture  | Scroll      |
| "Click"               | Left Click  |
| "Right Click"         | Right Click |
| "Scroll Up"           | Scroll Up   |
| "Scroll Down"         | Scroll Down |

---
---

---

# 💡 Future Enhancements

* Custom gesture training
* AI gesture classification
* Wake-word voice activation
* Multi-hand collaboration
* Desktop application installer
* Cross-platform support
* Customizable gesture mappings

---

# 📚 Learning Outcomes

This project demonstrates practical experience with:

* Computer Vision
* Human-Computer Interaction
* Real-Time Video Processing
* Gesture Recognition
* Voice Recognition
* Desktop Automation
* Object-Oriented Programming
* Python Project Architecture

---

# 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

1. Fork the repository.
2. Create a new branch.
3. Commit your changes.
4. Submit a pull request.

---

# 📄 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

**Tumukunta Srivalli**

If you found this project useful, consider giving it a ⭐ on GitHub.
