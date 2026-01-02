import cv2
import numpy as np
from datetime import datetime

img = cv2.imread("image.jpg", 0)

if img is None:
    print("Image not loaded")
    exit()

# Convert to float32
img_float = np.float32(img)

# DFT
dft = cv2.dft(img_float, flags=cv2.DFT_COMPLEX_OUTPUT)
dft_shift = np.fft.fftshift(dft)

# Magnitude Spectrum
mag = cv2.magnitude(dft_shift[:, :, 0], dft_shift[:, :, 1])
mag = 20 * np.log(mag + 1)

# Text
text = "akash prajapati | 220160116100 | " + datetime.now().strftime("%d-%m-%Y %H:%M:%S")

# Loop display
for title, image in zip(["Original Image", "Magnitude Spectrum"], [img, mag]):
    cv2.putText(image, text, (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, 255, 2)
    cv2.imshow(title, image)

cv2.waitKey(0)
cv2.destroyAllWindows()
