import cv2

# Load Haar Cascade
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

# Video Path
video_path = r"F:\Github\OpenCV\tests\video.mp4"

# Read Video
cap = cv2.VideoCapture(video_path)

# Check if video opened
if not cap.isOpened():
    print("Error opening video")
    exit()

# Video Properties
frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

fps = 20

# Save Output Video
out = cv2.VideoWriter(
    'output.mp4',
    cv2.VideoWriter_fourcc(*'mp4v'),
    fps,
    (frame_width, frame_height)
)

while True:

    # Read Frame
    ret, frame = cap.read()

    # End of video
    if not ret:
        break

    # Convert to Gray
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect Faces
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    # Draw Rectangles
    for (x, y, w, h) in faces:

        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

    # Save Frame
    out.write(frame)

    # Show Video
    cv2.imshow("Face Detection", frame)

    # Quit with q
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release Resources
cap.release()
out.release()

cv2.destroyAllWindows()

print("Done! Video saved as output.mp4")