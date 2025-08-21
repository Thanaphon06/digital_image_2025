import cv2
import numpy as np

# Read image in grayscale mode
img = cv2.imread('Fig0333.tif', 0)
img2 = cv2.imread('Fig0334.tif', 0)

# Check if image loaded properly
if img2 is None:
    print("Error: Image not found.")
else:
    # Apply blur
    im1 = cv2.blur(img2, (5, 5))
    
    # Apply box filter
    im2 = cv2.boxFilter(img2, -1, (15, 15), normalize=True)

    # Show result side by side
    cv2.imshow('Blur vs BoxFilter', np.hstack((im1, im2)))
    cv2.waitKey(0)
    cv2.destroyAllWindows()
