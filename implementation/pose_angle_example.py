import cv2
import mediapipe as mp
import numpy as np

mp_pose = mp.solutions.pose
pose = mp_pose.Pose()

def calculate_angle(a, b, c):
    a = np.array(a)
    b = np.array(b)
    c = np.array(c)

    # arctan2 gives the angle of the vector from b to each point
    # Subtracting the two angles gives the angle at joint b
    # This is the same vector math used in relative pose estimation in SLAM - angle between two vectors sharing a common point
    radians = np.arctan2(c[1]-b[1], c[0]-b[0]) - \
              np.arctan2(a[1]-b[1], a[0]-b[0])
    angle = np.abs(radians * 180.0 / np.pi)

    # Normalize to [0, 180] - joint angles don't exceed 180 degrees
    if angle > 180:
        angle = 360 - angle

    return angle

cap = cv2.VideoCapture(0)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # MediaPipe expects RGB - OpenCV reads BGR by default
    image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = pose.process(image)

    if results.pose_landmarks:
        landmarks = results.pose_landmarks.landmark

        # Extract hip, knee, ankle landmarks - normalized X/Y coordinates (0.0-1.0 relative to frame)
        # Z is relative depth estimate, not metric depth
        hip = [landmarks[mp_pose.PoseLandmark.LEFT_HIP.value].x,
               landmarks[mp_pose.PoseLandmark.LEFT_HIP.value].y]

        knee = [landmarks[mp_pose.PoseLandmark.LEFT_KNEE.value].x,
                landmarks[mp_pose.PoseLandmark.LEFT_KNEE.value].y]

        ankle = [landmarks[mp_pose.PoseLandmark.LEFT_ANKLE.value].x,
                 landmarks[mp_pose.PoseLandmark.LEFT_ANKLE.value].y]

        # Compute knee angle - hip-knee-ankle joint
        # Equivalent to computing relative pose between three landmark positions in a coordinate frame
        angle = calculate_angle(hip, knee, ankle)

        cv2.putText(frame, str(int(angle)),
                    (50, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1, (255, 255, 255), 2)

    cv2.imshow("Pose Angle", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()