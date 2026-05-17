import cv2
import numpy as np

def region_of_interest(img):
    height = img.shape[0]

    # Triangular ROI - isolates the road region ahead
    # Deliberately fixed geometry rather than learned segmentation:
    # faster, interpretable, no GPU required, sufficient for
    # structured road environments with predictable lane geometry
    polygon = np.array([
        [(200, height), (1100, height), (550, 250)]
    ])
    mask = np.zeros_like(img)
    cv2.fillPoly(mask, polygon, 255)

    # Zero out everything outside the triangle
    return cv2.bitwise_and(img, mask)

image = cv2.imread("road.jpg")
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Canny edge detection
# 50 = low threshold - edges below this are discarded
# 150 = high threshold - edges above this are kept
# Between 50-150: kept only if connected to a strong edge
edges = cv2.Canny(gray, 50, 150)

roi = region_of_interest(edges)

# Hough Line Transform parameters:
# rho=2 - distance resolution of the accumulator (pixels)
# np.pi/180 - angle resolution (1 degree)
# threshold=100 - minimum votes to qualify as a line
# minLineLength=40 - filters short noise segments
# maxLineGap=5 - max gap to connect broken line segments
# Values tuned for highway/road video - re-tune per environment
lines = cv2.HoughLinesP(roi, 2, np.pi/180, 100,
                        minLineLength=40, maxLineGap=5)

line_img = np.zeros_like(image)

if lines is not None:
    for line in lines:
        x1, y1, x2, y2 = line[0]
        cv2.line(line_img, (x1, y1), (x2, y2), (0, 255, 0), 3)

# Blend lane lines onto original image
result = cv2.addWeighted(image, 0.8, line_img, 1, 1)

cv2.imshow("Lane Detection", result)
cv2.waitKey(0)