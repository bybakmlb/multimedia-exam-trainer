import cv2, time

if not hasattr(cv2, "CascadeClassifier"):
    print('Нужен OpenCV 4: pip install "opencv-python<5"')
    raise SystemExit

faces = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
cam = cv2.VideoCapture(0)              # 0 - первая камера
if not cam.isOpened():
    print("Камера не найдена")
    raise SystemExit

last = time.time()
while True:
    ok, frame = cam.read()
    if not ok:
        break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)     # каскаду нужен серый кадр
    for (x, y, w, h) in faces.detectMultiScale(gray, 1.2, 5, minSize=(60, 60)):
        face = frame[y:y + h, x:x + w]                 # сначала y, потом x
        frame[y:y + h, x:x + w] = cv2.GaussianBlur(face, (51, 51), 0)

    now = time.time()
    fps = 1 / max(now - last, 0.001)
    last = now
    cv2.putText(frame, "FPS: " + str(int(fps)), (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.imshow("Faces, Esc - exit", frame)
    if cv2.waitKey(1) == 27:           # Esc
        break

cam.release()
cv2.destroyAllWindows()
