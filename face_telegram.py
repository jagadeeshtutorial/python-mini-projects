import cv2
import asyncio
from telegram import Bot

# 🔴 Telegram details
BOT_TOKEN = "8603508944:AAGG06FkPEaizID2Ri8IfSKlN1VwDXbOJLQ"
CHAT_ID = 8690213258

bot = Bot(token=BOT_TOKEN)

# Load OpenCV face detector
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

cap = cv2.VideoCapture(0)

sent = False  # to avoid spam messages

async def send_alert():
    await bot.send_message(
        chat_id=CHAT_ID,
        text="🚨 Face detected in camera!"
    )

async def main():
    global sent

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        # Draw rectangle on face
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x,y), (x+w, y+h), (255,0,0), 2)

        # Send Telegram message only once when face appears
        if len(faces) > 0 and not sent:
            await send_alert()
            sent = True

        # Reset when no face
        if len(faces) == 0:
            sent = False

        cv2.imshow("Face Detection", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

asyncio.run(main())