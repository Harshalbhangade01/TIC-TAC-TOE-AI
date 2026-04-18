import sys
import os
import cv2
import numpy as np

def detect_faces_haar(image_path, output_path=None):
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")

    img = cv2.imread(image_path)
    if img is None:
        print("Cannot load image")
        return 0

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 5)

    print("Faces detected:", len(faces))

    for i, (x, y, w, h) in enumerate(faces):
        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(img, "Face " + str(i + 1), (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

        roi_gray = gray[y:y + h, x:x + w]
        roi_color = img[y:y + h, x:x + w]
        eyes = eye_cascade.detectMultiScale(roi_gray)

        for (ex, ey, ew, eh) in eyes:
            cv2.rectangle(roi_color, (ex, ey), (ex + ew, ey + eh), (255, 0, 0), 2)

    if output_path is None:
        output_path = "output.jpg"

    cv2.imwrite(output_path, img)
    print("Saved to", output_path)

    cv2.imshow("Result", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    return len(faces)


def detect_faces_webcam():
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Cannot open webcam")
        return

    print("Press q to quit")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.1, 5)

        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        cv2.imshow("Webcam", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


def face_recognition_demo(known_dir, test_image):
    try:
        import face_recognition
    except:
        print("Install face_recognition library first")
        return

    known_encodings = []
    known_names = []

    for file in os.listdir(known_dir):
        if file.endswith(".jpg") or file.endswith(".png"):
            path = os.path.join(known_dir, file)
            img = face_recognition.load_image_file(path)
            enc = face_recognition.face_encodings(img)
            if enc:
                known_encodings.append(enc[0])
                known_names.append(os.path.splitext(file)[0])

    test_img = face_recognition.load_image_file(test_image)
    test_enc = face_recognition.face_encodings(test_img)
    locations = face_recognition.face_locations(test_img)

    img_cv = cv2.imread(test_image)

    for (encoding, loc) in zip(test_enc, locations):
        matches = face_recognition.compare_faces(known_encodings, encoding)
        distances = face_recognition.face_distance(known_encodings, encoding)

        best = np.argmin(distances)
        name = "Unknown"
        if matches[best]:
            name = known_names[best]

        top, right, bottom, left = loc
        cv2.rectangle(img_cv, (left, top), (right, bottom), (0, 255, 0), 2)
        cv2.putText(img_cv, name, (left, top - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    cv2.imwrite("result.jpg", img_cv)
    print("Result saved as result.jpg")

    cv2.imshow("Result", img_cv)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def main():
    while True:
        print("\n1. Image Detection")
        print("2. Webcam Detection")
        print("3. Face Recognition")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            path = input("Enter image path: ")
            detect_faces_haar(path)

        elif choice == "2":
            detect_faces_webcam()

        elif choice == "3":
            known = input("Enter known faces folder: ")
            test = input("Enter test image: ")
            face_recognition_demo(known, test)

        elif choice == "4":
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()