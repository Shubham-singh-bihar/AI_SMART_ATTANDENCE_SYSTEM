import cv2
import os
import csv


face_detector = cv2.CascadeClassifier("haarcascade/haarcascade_frontalface_default.xml")


csv_file = 'student_details.csv'


if not os.path.exists(csv_file):
    with open(csv_file, "w", newline="") as file:
        write = csv.writer(file)
        write.writerow(['StudentID','StudentName'])


student_id = input('Enter Student ID : ').strip()
student_name = input('Enter Student Name : ').strip()


if not student_id.isdigit():
    print("The Student ID is not valid.")
    exit()
if student_name == "":
    print("The Student name cannot be empty.")
    exit()


duplicate = False
with open(csv_file, "r") as file:
    reader = csv.reader(file)
    next(reader)
    for row in reader:
        if row[0] == student_id:
            duplicate = True
            break


if duplicate:
    print('Student ID already exists.')
    exit()


with open(csv_file, 'a', newline='') as file:
    writer = csv.writer(file)
    writer.writerow([student_id,student_name])


camera = cv2.VideoCapture(0)


images_count = 0
while True:
    success, frame = camera.read()
    if not success:
        print('Failed to capture frame.')
        break


    gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)


    faces =face_detector.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5, minSize=(100,100))
    
    for (x,y,w,h) in faces:
        images_count+=1
        face = gray[y:y+h,x:x+w]
        file_name = f"dataset/User.{student_id}.{images_count}.jpg"
        cv2.imwrite(file_name,face)
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
        cv2.imshow('Face detected',frame)
    


    if images_count>=100:
        print('Successfully captured 100 images.')
        break
    # if cv2.waitKey(1) & 0xFF == ord('q'):
    #     break
        
camera.release()
cv2.destroyAllWindows()









