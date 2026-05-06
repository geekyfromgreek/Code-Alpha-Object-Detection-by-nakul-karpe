# CodeAlpha - Real Time Object Detection 🎯

A real-time object detection system built using **YOLOv8**, **OpenCV** and **cvzone**.  
This project captures video from your webcam and detects objects in real time with bounding boxes and confidence scores.

> Built as part of the **CodeAlpha Internship** program.

---

## 📸 Features

- Real-time webcam object detection
- YOLOv8 nano model (fast and lightweight)
- Bounding boxes with corner styling
- Confidence score display on each object
- Can detect 80 different object types (COCO dataset)
- Simple and beginner-friendly code

---

## 🗂️ Project Structure

```
CodeAlpha_Object_Detection/
│
├── main.py              # Main detection script
├── requirements.txt     # Python dependencies
├── coco.txt             # Class names (80 COCO classes)
├── yolov8n.pt           # YOLOv8 nano model (auto-downloads on first run)
└── README.md            # This file
```

---

## ⚙️ Setup Instructions

### 1. Prerequisites

Make sure you have **Python 3.8+** installed on your system.  
You can check by running:

```bash
python --version
```

### 2. Clone the Repository

```bash
git clone https://github.com/your-username/CodeAlpha_Object_Detection.git
cd CodeAlpha_Object_Detection
```

### 3. Create a Virtual Environment (recommended)

```bash
python -m venv venv
```

Activate it:

- **Windows:**
  ```bash
  venv\Scripts\activate
  ```
- **Mac/Linux:**
  ```bash
  source venv/bin/activate
  ```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- `opencv-python` — for webcam and image processing
- `ultralytics` — for the YOLOv8 model
- `cvzone` — for fancy bounding boxes and text

### 5. About the Model File

The **yolov8n.pt** model file will be **automatically downloaded** the first time you run the program. You don't need to download it manually.

---

## ▶️ How to Run

Make sure your webcam is connected, then run:

```bash
python main.py
```

- The webcam window will open up showing real-time detections.
- Press **`q`** to quit the program.

---

## 🔍 How It Works

1. The webcam captures video frames
2. Each frame is passed to the YOLOv8 model
3. The model returns detected objects with their positions and confidence
4. Bounding boxes and labels are drawn on the frame using cvzone
5. The processed frame is displayed in real time

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Programming language |
| OpenCV | Webcam access and image display |
| YOLOv8 | Object detection model |
| cvzone | Bounding box styling |

---

## 📋 COCO Classes

The model can detect **80 different objects** including:

person, bicycle, car, motorbike, bus, truck, dog, cat, bird, laptop, cell phone, bottle, chair, tv monitor, and many more.

Full list is available in `coco.txt`.

---

## 📝 Notes

- Make sure no other application is using the webcam when you run this.
- If the webcam doesn't open, try changing `cv2.VideoCapture(0)` to `cv2.VideoCapture(1)` in `main.py`.
- The YOLOv8 nano model is used for speed. For better accuracy, you can switch to `yolov8s.pt` or `yolov8m.pt`.

---

## 👨‍💻 Author

**Your Name**  
CodeAlpha Intern  
[GitHub](https://github.com/your-username)

---

## 📄 License

This project is for educational purposes as part of the CodeAlpha internship.
