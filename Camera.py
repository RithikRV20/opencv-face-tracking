import cv2

face_classifier = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
cam = cv2.VideoCapture(0)

face_lock = False


frame_width = int(cam.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(cam.get(cv2.CAP_PROP_FRAME_HEIGHT))


def bounding_box(vid): 
    gray_frame = cv2.cvtColor(vid, cv2.COLOR_BGR2GRAY)
    faces = face_classifier.detectMultiScale(gray_frame, 1.1, 5, minSize=(60, 60))
    for(x, y, w, h) in faces:
        cv2.rectangle(vid, (x-10, y-10), (x + w + 10, y + h + 10), (0, 255, 0), 4)
    return faces

while True:
    ret, frame = cam.read();
    if not ret:
        break   
    faces = bounding_box(frame)
    imgX, imgY = frame_width//2, frame_height//2
    if face_lock and len(faces) > 0:
        counter = 0
        
        for (x, y, w, h) in faces:
            if (w*h) > counter:
                imgX, imgY = int(x+w//2), int(y+h//2)
                counter = w*h
    
    x1 = max(0, int(imgX-frame_width//4)) 
    x2 = min(frame_width, int(imgX + frame_width//4))
    y1 = max(0, int(imgY-frame_height//4)) 
    y2 = min(frame_height, int(imgY + frame_height//4))
    if x1 == 0:
        x2 = int(frame_width//2)
    if x2 == frame_width:
        x1 = int(frame_width//2)
    if y1 == 0:
        y2 = int(frame_height//2)
    if y2 == frame_width:
        y1 = int(frame_height//2)
    cropped_frame = frame[y1:y2, x1:x2]

    cv2.imshow('Camera', cropped_frame)
    if cv2.waitKey(1) == ord('z'):
        face_lock = not face_lock    
    elif cv2.waitKey(1) == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()
