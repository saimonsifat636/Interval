from turtle import width

import cv2
print(cv2.__version__)

image=cv2.imread('C:\\Interval\\OpenCV\\IMG_9571.png')
image = cv2.resize(image, (800, 800))
cv2.imshow('Image',image)
cv2.waitKey(0)
cv2.destroyAllWindows()
