import streamlit as st
import cv2
import mediapipe as mp
import numpy as np
import os
import time

st.title("AI Smart Classroom Attention Detector")

if not os.path.exists("captures"):
    os.makedirs("captures")

mp_face_detection = mp.solutions.face_detection
mp_face_mesh = mp.solutions.face_mesh

face_detection = mp_face_detection.FaceDetection(min_detection_confidence=0.6)
face_mesh = mp_face_mesh.FaceMesh()

cap = cv2.VideoCapture(0)

frame_window = st.image([])

sleep_counter = 0

LEFT_EYE = [33,160,158,133,153,144]
RIGHT_EYE = [362,385,387,263,373,380]

sleep_threshold = 0.20

def eye_aspect_ratio(eye):

    A = np.linalg.norm(eye[1] - eye[5])
    B = np.linalg.norm(eye[2] - eye[4])
    C = np.linalg.norm(eye[0] - eye[3])

    ear = (A + B) / (2.0 * C)

    return ear

while cap.isOpened():

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame,1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    face_results = face_detection.process(rgb)
    mesh_results = face_mesh.process(rgb)

    status = "Attentive"

    if face_results.detections:

        for detection in face_results.detections:

            bbox = detection.location_data.relative_bounding_box

            h,w,_ = frame.shape

            x = int(bbox.xmin * w)
            y = int(bbox.ymin * h)
            bw = int(bbox.width * w)
            bh = int(bbox.height * h)

            if mesh_results.multi_face_landmarks:

                for face_landmarks in mesh_results.multi_face_landmarks:

                    left_eye = []
                    right_eye = []

                    for i in LEFT_EYE:
                        point = face_landmarks.landmark[i]
                        left_eye.append([point.x * w, point.y * h])

                    for i in RIGHT_EYE:
                        point = face_landmarks.landmark[i]
                        right_eye.append([point.x * w, point.y * h])

                    left_eye = np.array(left_eye)
                    right_eye = np.array(right_eye)

                    ear_left = eye_aspect_ratio(left_eye)
                    ear_right = eye_aspect_ratio(right_eye)

                    ear = (ear_left + ear_right) / 2

                    if ear < sleep_threshold:
                        sleep_counter += 1
                    else:
                        sleep_counter = 0

                    nose = face_landmarks.landmark[1]

                    nose_x = int(nose.x * w)

                    face_center = x + bw//2

                    if sleep_counter > 15:

                        status = "Sleeping"
                        color = (0,0,255)

                        filename = f"captures/sleep_{int(time.time())}.jpg"
                        cv2.imwrite(filename,frame)

                    else:

                        if abs(nose_x - face_center) > bw * 0.15:

                            status = "Head Turned"
                            color = (0,0,255)

                            filename = f"captures/distracted_{int(time.time())}.jpg"
                            cv2.imwrite(filename,frame)

                        else:

                            status = "Attentive"
                            color = (0,255,0)

                    cv2.rectangle(frame,(x,y),(x+bw,y+bh),color,3)

    cv2.putText(frame,f"Status: {status}",(20,40),
                cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),3)

    frame_window.image(frame,channels="BGR")

cap.release()