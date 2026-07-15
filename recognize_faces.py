import cv2
import pandas as pd
import os
from datetime import datetime


face_detector = cv2.CascadeClassifier('haarcascade/haarcascade_frontalface_default.xml')
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("trainer/trainer.yml")


students = pd.read_csv('student_details.csv')
os.makedirs('attendance',exist_ok=True)
today = datetime.now().strftime('%d-%m-%Y')
attendance_file = f"attendance/Attendance_{today}.csv"


if not os.path.exists(attendance_file):
    attendance = pd.DataFrame(columns=['StudentID','StudentName','Date','Time'])
    attendance.to_csv(attendance_file,index=False)


camera = cv2.VideoCapture(0)
while True:
    success, frame = camera.read()
    if not success:
        print('Unable to read the camera.')
        break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_detector.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5,minSize=(100,100))
    for (x,y,w,h) in faces:
        face = gray[y:y+h,x:x+w]
        student_id, confidence = recognizer.predict(face)
        if confidence<60:
            student = students[students['StudentID']==student_id]
            if not student.empty:
                student_name = student.iloc[0]['StudentName']


                attendance = pd.read_csv(attendance_file)
                if student_id not in attendance['StudentID'].values:
                    current_time = datetime.now().strftime('%H:%M:%S')
                    new_record = pd.DataFrame({'StudentID':[student_id],
                                            'StudentName':[student_name],
                                            'Date':[today],
                                            'Time':[current_time]})
                    attendance = pd.concat([attendance,new_record],ignore_index=True)
                    attendance.to_csv(attendance_file,index = False)


                    cv2.putText(frame,"Attendance Marked",(x,y-30), cv2.FONT_HERSHEY_COMPLEX,0.8,(0,255,0),2)  
                else:
                    cv2.putText(frame,"Already Marked",(x,y-30), cv2.FONT_HERSHEY_COMPLEX,0.8,(0,255,255),2)


                cv2.rectangle(frame, (x,y),(x+w,y+h),(0,255,0),2)
                cv2.putText(frame,student_name,(x,y-40), cv2.FONT_HERSHEY_COMPLEX,0.8,(0,255,0),2)
                cv2.putText(frame,f'Confidence : {confidence:.2f}',(x,y-10), cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,0),2)
            else:
                cv2.rectangle(frame, (x,y),(x+w,y+h),(0,0,255),2)
                cv2.putText(frame,"Student Not Found.",(x,y-10), cv2.FONT_HERSHEY_COMPLEX,0.8,(0,0,255),2)  
        else:
            cv2.rectangle(frame, (x,y),(x+w,y+h),(0,0,255),2)
            cv2.putText(frame,"Unknown",(x,y-10), cv2.FONT_HERSHEY_COMPLEX,0.8,(0,0,255),2)  
    cv2.imshow('Checking...',frame)        


    if cv2.waitKey(1) & 0xFF == ord('q'):
        break  
camera.release()
cv2.destroyAllWindows()