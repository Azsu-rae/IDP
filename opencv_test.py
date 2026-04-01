import cv2
import os

imgpth = os.path.expanduser("~/datasets/Moh_s/scolarity_filtered.jpg")
im = cv2.imread(imgpth, cv2.IMREAD_COLOR)
cv2.imshow("testing", im)
cv2.waitKey(0)
