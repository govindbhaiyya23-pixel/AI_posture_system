# 🧍 AI Posture Detection System

A real-time AI-powered posture detection system built using **Python**, **OpenCV**, and **MediaPipe**. The application monitors posture through a webcam, provides live feedback, voice alerts, posture scoring, and automatically generates a PDF report with performance graphs.

---

## 🚀 Features

- ✅ Real-time posture detection
- ✅ Neck angle detection
- ✅ Spine angle detection
- ✅ Posture score (0–100)
- ✅ Good / Bad posture classification
- ✅ Sitting / Standing detection
- ✅ Head tilt detection
- ✅ Face distance estimation
- ✅ Voice alerts
- ✅ Real-time dashboard
- ✅ FPS monitoring
- ✅ CSV logging
- ✅ Automatic PDF report
- ✅ Graph generation
- ✅ Full-screen mode

---

## 🛠 Technologies Used

- Python
- OpenCV
- MediaPipe
- NumPy
- Pandas
- Matplotlib
- ReportLab
- pyttsx3

---

## 📂 Project Structure

AI_Posture_System/

├── main.py

├── config.py

├── posture_detector.py

├── posture_classifier.py

├── pose_utils.py

├── dashboard.py

├── distance_estimator.py

├── logger.py

├── report_generator.py

├── requirements.txt

├── README.md

├── .gitignore

---

## 📊 Generated Reports

The system automatically generates:

- Posture_Report.pdf
- posture_log.csv

Graphs:

- Posture Score vs Time
- Neck Angle vs Time
- Spine Angle vs Time
- Distance from Camera

---

## ▶ Installation

```bash
git clone https://github.com/govindbhaiyya23/AI_Posture_System.git

cd AI_Posture_System

pip install -r requirements.txt
```

---

## ▶ Run

```bash
python main.py
```

---

## ⌨ Controls

| Key | Function |
|------|----------|
| F | Fullscreen |
| ESC | Window Mode |
| Q | Quit |

---

## 👨‍💻 Author

Govind Bhaiyya

GitHub:
https://github.com/govindbhaiyya23