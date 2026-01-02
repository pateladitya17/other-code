import cv2
import numpy as np
from datetime import datetime

img = cv2.imread("image.jpg", 0)

# Low pass filter (Blur)
low_pass = cv2.GaussianBlur(img, (5,5), 0)

# High pass filter (Laplacian)
high_pass = cv2.Laplacian(img, cv2.CV_64F)

text = f"akash prajapati | 220160116100 | {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}"

for i, im in enumerate([img, low_pass, high_pass]):
    cv2.putText(im, text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, 255, 2)
    cv2.imshow(["Original", "low_pass", "high_pass"][i], im)

cv2.imshow("Original", img)
cv2.imshow("Low Pass", low_pass)
cv2.imshow("High Pass", high_pass)

cv2.waitKey(0)
cv2.destroyAllWindows()
