import os 
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import cv2

image=cv2.imread("gray_img.png")
img=image.copy()
# cv2.imshow("gray",image)
text="lets see what happens "
cv2.line(img,(200,300),(500,100),(5,255,255),thickness=5,lineType=cv2.LINE_AA)
cv2.circle(img,(200,300),100,(40,100,255),thickness=8,lineType=cv2.LINE_AA)
cv2.circle(img,(500,100),100,(40,100,255),thickness=8,lineType=cv2.LINE_AA)
cv2.rectangle(img,(90,125),(1000,700),(40,40,233),thickness=9,lineType=cv2.LINE_AA)
cv2.putText(img,text,(200,700),fontFace=cv2.FONT_HERSHEY_PLAIN,fontScale=2.5,color=(40,250,50),thickness=5,lineType=cv2.LINE_AA)
plt.imshow(img[:,:,::-1])

plt.show()
cv2.waitKey(0)