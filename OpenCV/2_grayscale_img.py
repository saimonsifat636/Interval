import cv2
image=cv2.imread("C:\Interval\OpenCV\IMG_9571.png")  #read a pic from a file
image=cv2.resize(image,(600,800))  #resize the picture size
cv2.imshow("image",image)      #showing the picture
gray_img=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)    # converting an image to a grayscale image
cv2.imshow("gRAY_ image",gray_img)
cv2.waitKey(0)      # hold image untill user close It.
cv2.destroyAllWindows()        # it will close all the window.