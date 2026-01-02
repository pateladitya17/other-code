import cv2
from datetime import datetime

img = cv2.imread("image.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
neg = 255 - gray

text = f"akash prajapati | 220160116100 | {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}"

for i, im in enumerate([img, gray, neg]):
    cv2.putText(im, text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, 255, 2)
    cv2.imshow(["Original", "Gray", "Negative"][i], im)

cv2.waitKey(0)
cv2.destroyAllWindows()
