import cv2
import numpy as np 

path = r'geo.jpg'

img = cv2.imread(path)
resize = cv2.resize(img, (480, 480))
gray_img = cv2.cvtColor(resize , cv2.COLOR_BGR2GRAY)

gray_3channel = cv2.cvtColor(gray_img, cv2.COLOR_GRAY2BGR)

im1 = cv2.blur(gray_3channel,(5,5))
img2 = cv2.Laplacian(gray_3channel, -1, ksize=3)
img3 = im1  + img2

cv2.imshow('homework', np.hstack((gray_3channel,im1,img2,img3)))
cv2.waitKey(0)
cv2.destroyAllWindows()