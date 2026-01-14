import os
import face_recognition
import pickle

def encode_known_faces(face_dir='data/faces'):
    encodings = {}
    for filename in os.listdir(face_dir):
        if filename.endswith(".jpg"):
            name = filename.split('.')[0]
            img_path = os.path.join(face_dir, filename)
            image = face_recognition.load_image_file(img_path)
            encoding = face_recognition.face_encodings(image)
            if encoding:
                encodings[name] = encoding[0]
    with open("data/face_encodings.pkl", "wb") as f:
        pickle.dump(encodings, f)
    print(f"Saved encodings for {len(encodings)} students.")

if __name__ == "__main__":
    encode_known_faces()
