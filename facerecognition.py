import cv2

from datetime import datetime

face_classifier = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

cap = cv2.VideoCapture(0)

reccolor = (150,30,190)

def detect_bouncing_box(vid):
    pipis = cv2.cvtColor(vid, cv2.COLOR_BGR2HLS)
    #pipis = cv2.flip(pipis, 1)
    faces = face_classifier.detectMultiScale(pipis, 1.1, 5, minSize=(40, 40))
    print("Faces:", len(faces))

    for (x, y, w, h) in faces:
        cv2.rectangle(vid, (x, y), (x + w, y + h), reccolor, 2)
    return faces

while True:
    ok, frame = cap.read()
    if not ok:
        break

    faces = detect_bouncing_box(frame)

    face_count = len (faces)
    cv2.putText(frame, f"Faces:  {face_count}", (10, 30), cv2.FONT_HERSHEY_SCRIPT_SIMPLEX, 1, (0,0,0), 2)
    cv2.imshow("face recognition", frame)

    key = cv2.waitKey(1)
    if key % 256 == 27:  #esc button
        break
    elif key % 256 ==ord("5"):
        (153,47,98)
    elif key % 256 == ord("4"):
        (0,0,0)
    elif key % 256 == ord("3"):
        (6,6,150)
    elif key % 256 == ord(' '):
        print("space is activated")
        now = datetime.now()
        imgName = "frame_at_time" + str(now.hour) + "." + str(now.minute) + "." + str(now.second) + ".png"
        cv2.imwrite(imgName, frame)
        print("Image saved: ", imgName)



cap.release()
cv2.destroyAllWindows()