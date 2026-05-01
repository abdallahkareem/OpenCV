import numpy as np
import cv2


img1 = cv2.imread("Lenna.png")
img2 = cv2.imread("Lolo.png")

result = cv2.add(img1, img2)

cv2.imshow("Image 1", img1)
cv2.imshow("Image 2", img2)
cv2.imshow("Added Image", result)

cv2.waitKey(0)
cv2.destroyAllWindows()
