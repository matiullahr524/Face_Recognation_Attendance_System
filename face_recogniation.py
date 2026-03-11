import cv2
import mysql.connector

faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("classifier.xml")

video = cv2.VideoCapture(0)

def get_student_info(roll):

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="face_recognizer"
    )

    cursor = conn.cursor()

    cursor.execute("SELECT name FROM student WHERE roll=%s",(roll,))
    result = cursor.fetchone()

    conn.close()

    if result:
        return result[0]
    else:
        return "Unknown"


while True:

    ret,img = video.read()

    gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

    faces = faceCascade.detectMultiScale(gray,1.3,5)

    for(x,y,w,h) in faces:

        id,confidence = recognizer.predict(gray[y:y+h,x:x+w])

        if confidence < 70:

            name = get_student_info(id)

            text = str(name)

        else:
            text = "Unknown"

        cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),3)

        cv2.putText(img,text,(x,y-10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,(255,255,255),2)

    cv2.imshow("Face Recognition",img)

    if cv2.waitKey(1)==13:
        break

video.release()
cv2.destroyAllWindows()