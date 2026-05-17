import cv2

video = cv2.VideoCapture("video.mp4")

# CSRT selected here - highest accuracy among OpenCV trackers
# For real-time low-latency use: cv2.TrackerMOSSE_create()
# For balanced default: cv2.TrackerKCF_create()
# Tracker choice is deployment-context dependent - not a ranking
tracker = cv2.TrackerCSRT_create()

ret, frame = video.read()

# Detection initializes the tracker - bounding box provided manually here, in a full pipeline this comes from the detection module
bbox = cv2.selectROI("Select Object", frame, False)
tracker.init(frame, bbox)

while True:
    ret, frame = video.read()
    if not ret:
        break

    # Tracking maintains state between detection runs - much faster than running DNN detection every frame
    success, box = tracker.update(frame)

    if success:
        x, y, w, h = [int(v) for v in box]
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
    else:
        # Tracking failure - in a full pipeline, this would trigger re-detection to reinitialize the tracker
        cv2.putText(frame, "Tracking Failure", (50, 80),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    cv2.imshow("Tracking", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

video.release()
cv2.destroyAllWindows()