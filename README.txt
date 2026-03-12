=========================================
AI Smart Classroom Attention Detector
=========================================

Developed by : Ramakrishnan J
Year         : 2026
Technologies : Python, Computer Vision,
               Deep Learning, OpenCV,
               MediaPipe, Streamlit, NumPy.
Project Type : AI-based Classroom Monitoring & Attention Detection System

---------------------------------------------------------
ABOUT THE PROJECT
---------------------------------------------------------

The AI Smart Classroom Attention Detector monitors
student engagement during classes using computer
vision techniques.

The system detects student faces, tracks eye activity,
and analyzes head orientation to determine whether a
student is attentive, sleeping, or turning their head
away from the class.

If inattentive behavior such as sleeping is detected,
the system highlights the student with a red bounding
box and captures an image for monitoring purposes.

This project helps teachers understand student
engagement levels in classrooms.

---------------------------------------------------------
CORE HIGHLIGHTS
---------------------------------------------------------

* Real-time student attention monitoring
* Face detection and facial landmark tracking
* Eye analysis for sleep detection
* Head orientation detection for classroom focus
* Automatic screenshot capture of inattentive students
* Visual bounding box indicators for attention status
* Lightweight real-time monitoring dashboard

---------------------------------------------------------
HOW THE SYSTEM WORKS
---------------------------------------------------------

* Webcam captures real-time classroom video
* Face detection identifies student faces
* Facial landmarks are extracted using MediaPipe
* Eye landmarks are analyzed to detect sleep behavior
* Head orientation is analyzed to detect head turns
* System determines student attention status
* If sleeping is detected, image is captured automatically
* Results are displayed in the Streamlit dashboard

---------------------------------------------------------
TECHNOLOGIES USED
---------------------------------------------------------

Core:
* Python
* Computer Vision
* Deep Learning

Frameworks:
* Streamlit

Libraries & Tools:
* OpenCV
* MediaPipe
* NumPy

---------------------------------------------------------
REQUIRED LIBRARIES
---------------------------------------------------------

pip install streamlit opencv-python mediapipe numpy

---------------------------------------------------------
TO RUN THE PROJECT
---------------------------------------------------------

streamlit run app.py

---------------------------------------------------------
NOTES
---------------------------------------------------------

* Detection accuracy depends on lighting and webcam quality
* Head orientation detection may vary with extreme angles
* Designed for educational AI experimentation
* Can be extended for multi-student classroom monitoring
* Future improvements may include attention analytics
  and teacher dashboards