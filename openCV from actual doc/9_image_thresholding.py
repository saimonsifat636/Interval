# image thresholding is a process to convert grayscale image to binary image. 
# syntax => 
# .........cv2.threshold(src,   thresh_value,  max_value, thresh_method_type)..........
# if the pixel value is greater than the thresh_vlaue than it will make it max value otherwise make it 0 .          types of threshold are: 1. THRESH_BINARY , 2.THRESH_BINARY_INV , 3.THRESH_TRUNC , 3.THRESH_TOZERO , 4.THRESH_TOZERO_INV

# cv2.adaptiveThreshold(src,maxvalue, adaptive_method, threshold_type, block_size, c)
# adaptive_method ->ADAPTIVE_THRESH_MEAN_C     OR        ADAPTIVE_THRESH_GAUSSIAN_C
# BLOCK_SIZE +> we use it for mean purpose (it should be odd ) 







import os 
import cv2
import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt


image=cv2.imread("building-windows.jpg")
image=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
retval, thresh_img=cv2.threshold(image,100,255,cv2.THRESH_BINARY)


plt.figure(figsize=(100,100))
plt.subplot(121)
plt.imshow(image)
plt.title("original")

plt.subplot(122)
plt.imshow(thresh_img)
plt.title("threshed_image")



image2=cv2.imread("Piano_Sheet_Music.png")
image2=cv2.cvtColor(image2,cv2.COLOR_BGR2GRAY)
adaptive_img=cv2.adaptiveThreshold(image2,255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY,9,3)

plt.figure(figsize=(100,100))
plt.subplot(121)
plt.imshow(image2,cmap="gray")
plt.title("original")



plt.subplot(122)
plt.imshow(adaptive_img ,cmap="gray")
plt.title("adaptive_img")
plt.show()