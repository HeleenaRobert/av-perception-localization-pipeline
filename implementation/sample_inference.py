import cv2

# Load MobileNet-SSD model in Caffe format
# deploy.prototxt defines the network architecture
# caffemodel contains the pretrained weights
net = cv2.dnn.readNetFromCaffe(
    "deploy.prototxt",
    "mobilenet.caffemodel"
)

image = cv2.imread("image.jpg")
h, w = image.shape[:2]

# MobileNet-SSD specific preprocessing:
# 0.007843 = 1/127.5 - scales pixel values to [-1, 1]
# 127.5 - mean subtraction, centers input distribution
# (300, 300) - fixed input resolution this model was trained on
# Using wrong values here silently degrades detection quality
blob = cv2.dnn.blobFromImage(image, 0.007843, (300, 300), 127.5)
net.setInput(blob)

# Forward pass - most compute-intensive step in the pipeline
detections = net.forward()

for i in range(detections.shape[2]):
    confidence = detections[0, 0, i, 2]

    # Confidence threshold - tunable parameter
    # Lower = more detections, more false positives
    # Higher = fewer detections, higher precision
    if confidence > 0.5:
        # Scale normalized coords back to image dimensions
        box = detections[0, 0, i, 3:7] * [w, h, w, h]
        (x1, y1, x2, y2) = box.astype("int")

        cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)

cv2.imshow("Detection", image)
cv2.waitKey(0)