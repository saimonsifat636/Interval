import os 
import matplotlib.pyplot as plt
import pandas as pd 
import numpy as np
import cv2

image=cv2.imread("image.jpeg")
# for fliping we need to use cv2.flip(src,flag)   there are 3 types of flag 0-> fliping around x axis  ,   1-> fliping around y axis  & -1-> fliping around both axis.

plt_img=image[:,:,::-1]
plt.figure(figsize=(50,60))
plt.subplot(241)
plt.imshow(plt_img)
plt.title("original image")


resized=cv2.resize(plt_img,(500,500))
plt.subplot(242)
plt.imshow(resized)
plt.title("resize image")


x_flip=cv2.flip(plt_img,0)
plt.subplot(243)
plt.imshow(x_flip)
plt.title("x _ flip")


y_flip=cv2.flip(plt_img,1)
plt.subplot(244)
plt.imshow(y_flip)
plt.title("y _ flip")


xy_flip=cv2.flip(plt_img,-1)
plt.subplot(245)
plt.imshow(xy_flip)
plt.title("xy _ flip(both)")


plt.show()