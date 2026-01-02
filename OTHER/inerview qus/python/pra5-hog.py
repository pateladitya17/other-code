import cv2
from datetime import datetime

img = cv2.imread("image.jpg", 0)

if img is None:
    print("Image not loaded")
    exit()

# SIFT
sift = cv2.SIFT_create()
kp, des = sift.detectAndCompute(img, None)

output = cv2.drawKeypoints(img, kp, None)

# Text info
text = "Akash Prajapati | 220160116100 | " + datetime.now().strftime("%d-%m-%Y %H:%M:%S")

# Add text
cv2.putText(output, text, (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX, 0.6, 255, 2)

# Display
cv2.imshow("SIFT Features", output)
cv2.waitKey(0)
cv2.destroyAllWindows()
