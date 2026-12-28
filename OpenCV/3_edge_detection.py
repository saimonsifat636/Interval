import cv2
image=cv2.imread("C:\Interval\OpenCV\IMG_9571.png")
image=cv2.resize(image,(600,800))
gray_img=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
image_EDGE=cv2.Canny(gray_img,50,150)
cv2.imshow('EDGE',image_EDGE)
cv2.waitKey(0)
cv2.destroyAllWindows()