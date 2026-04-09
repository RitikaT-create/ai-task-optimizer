import cv2

def detect_face_emotion():
    cap = cv2.VideoCapture(0)
    ret, frame = cap.read()
    cap.release()

    if not ret:
        return "No Face", 0

    # Dummy logic (for demo/project)
    return "neutral", 0.9