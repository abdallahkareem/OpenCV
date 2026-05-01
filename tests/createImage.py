import numpy as np
import cv2


img = np.zeros((512,512,3),np.uint8)

img = cv2.line(img,(0,0),(511,511),(0,255,0),5)
img = cv2.circle(img,(255,255),80,(0,255,0),-1)

cv2.imshow("black",img)
cv2.waitKey(0)
cv2.destroyAllWindows()
