import cv2
import os
import numpy as np
from PIL import Image


recognizer = cv2.face.LBPHFaceRecognizer_create()


dataset_path = 'dataset'
image_paths = [os.path.join(dataset_path, image) for image in os.listdir(dataset_path)]


face_samples = []
student_ids = []


for image_path in image_paths:
    image=Image.open(image_path).convert('L')
    image_numpy = np.array(image, dtype='uint8')
    file_name = os.path.basename(image_path)
    student_id = int(file_name.split('.')[1])
    face_samples.append(image_numpy)
    student_ids.append(student_id)


recognizer.train(face_samples,np.array(student_ids))


os.makedirs('trainer',exist_ok=True)
recognizer.write('trainer/trainer.yml')
