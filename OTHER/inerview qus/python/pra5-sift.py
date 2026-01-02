import cv2
from datetime import datetime

img = cv2.imread("image.jpg", 0)

# SIFT
sift = cv2.SIFT_create()
keypoints, descriptors = sift.detectAndCompute(img, None)

output = cv2.drawKeypoints(img, keypoints, None)

# Text info
text = "akash prajapati | 220160116100 | " + datetime.now().strftime("%d-%m-%Y %H:%M:%S")

# Add text on output image
cv2.putText(output, text, (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX, 0.6, 255, 2)

# Show result
cv2.imshow("SIFT Features", output)
cv2.waitKey(0)
cv2.destroyAllWindows()
