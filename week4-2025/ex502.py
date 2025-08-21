import cv2
import numpy as np

# image path 
path = r'Fig0333.tif'
path2 = r'Fig0334.tif'
# using imread()  
img = cv2.imread(path2)
im1 = cv2.blur(img,(5,5))
im3 = cv2.medianBlur(im1,7)
cv2.imshow('blur & medain filter', np.hstack((img,im1, im3)))
cv2.waitKey(0);
cv2.destroyAllWindows();
#cv2.waitKey(1)  
