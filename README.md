#  AI Smart Attendance System

An AI-powered Smart Attendance System built with **Python**, **OpenCV**, and the **LBPH Face Recognizer**. The system automatically detects and recognizes students' faces through a webcam and records attendance with the current date and time.

---

##  Project Overview

Traditional attendance systems are time-consuming and prone to errors. This project automates attendance using face recognition.

The system:
- Registers students.
- Captures face images.
- Trains a face recognition model.
- Recognizes students in real time.
- Marks attendance automatically.

---

##  Features

-  Student Registration
-  Face Dataset Creation (100 Images per Student)
-  Face Recognition using LBPH Algorithm
-  Real-Time Face Detection
-  Automatic Attendance Marking
-  Date & Time Recording
-  Prevents Duplicate Attendance
-  CSV-Based Student Database

---

##  Technologies Used

- Python
- OpenCV
- OpenCV-Contrib
- NumPy
- Pandas
- Pillow (PIL)
- Haar Cascade Classifier
- LBPH Face Recognizer

---

##  Project Structure

```text
AI_SMART_ATTENDANCE_SYSTEM/
│
├── attendance/
├── dataset/
├── haarcascade/
├── trainer/
├── screenshots/
│   ├── capture_faces.png
│   └── recognize_faces.png
│
├── capture_faces.py
├── train_model.py
├── recognize_faces.py
├── student_details.csv
└── README.md
```

---

##  Installation

Clone the repository:

```bash
git clone https://github.com/YourUsername/AI_SMART_ATTENDANCE_SYSTEM.git
```

Move into the project folder:

```bash
cd AI_SMART_ATTENDANCE_SYSTEM
```

Install required libraries:

```bash
pip install opencv-contrib-python numpy pandas pillow
```

---

##  How to Run

### Step 1 – Capture Student Faces

```bash
python capture_faces.py
```

- Enter Student ID.
- Enter Student Name.
- The webcam opens automatically.
- The system captures **100 face images** and saves them in the `dataset` folder.

---

### Step 2 – Train the Model

```bash
python train_model.py
```

The system trains the LBPH Face Recognizer and creates:

```text
trainer/trainer.yml
```

---

### Step 3 – Recognize Faces & Mark Attendance

```bash
python recognize_faces.py
```

The webcam starts.

If the student is recognized:

- Student Name is displayed.
- Attendance is marked automatically.
- Date and Time are saved.
- Duplicate attendance is prevented.

Press **Q** to close the application.

---

##  Working Flow

```text
Student Registration
        │
        ▼
Capture 100 Face Images
        │
        ▼
Train LBPH Model
        │
        ▼
Open Webcam
        │
        ▼
Detect Face
        │
        ▼
Recognize Student
        │
        ▼
Mark Attendance
        │
        ▼
Save Attendance in CSV
```

---

##  Project Screenshots

###  Face Capture

The system captures 100 facial images of a student for training the recognition model.

![Face Capture](screenshots/capture_faces.png)

---

###  Attendance Recognition

The system recognizes the registered student in real time and automatically marks attendance.

![Attendance Recognition](screenshots/recognize_faces.png)

---

##  Output Files

### Student Details

```text
student_details.csv
```

Stores:

- Student ID
- Student Name

---

### Attendance Records

```text
attendance/Attendance_DD-MM-YYYY.csv
```

Stores:

- Student ID
- Student Name
- Date
- Time

---

##  Future Improvements

- GUI using Tkinter or PyQt
- MySQL Database Integration
- Face Mask Detection
- Deep Learning Face Recognition
- Cloud Attendance Storage
- Email Notifications
- Multi-Camera Support

---

##  Author

**Shubham Singh**


---
