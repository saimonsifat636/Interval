import os 
import cv2
import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt

coca=cv2.imread("img.png")
coca=cv2.cvtColor(coca,cv2.COLOR_BGR2RGB)
coca_w =coca.shape[0]
coca_h=coca.shape[1]
plt.figure(figsize=(80,80))
plt.subplot(331)
plt.imshow(coca)
plt.title("coca-cola")

bg=cv2.imread("checkerboard_color.png")
bg=cv2.cvtColor(bg,cv2.COLOR_BGR2RGB)



plt.subplot(332)
plt.imshow(bg)
plt.title("original_backG")



aspact_ratio=coca_w/bg.shape[1]

dim=(coca_w,int(bg.shape[0] * aspact_ratio))
required_bg=cv2.resize(bg,dim,interpolation=cv2.INTER_AREA)

plt.subplot(333)
plt.imshow(required_bg)
plt.title("required_BG")


coca_gray=cv2.cvtColor(coca,cv2.COLOR_RGB2GRAY)
ret,threshold_img=cv2.threshold(coca_gray,200,255,cv2.THRESH_BINARY)
plt.subplot(334)
plt.imshow(threshold_img)
plt.title("threshold_img")


inv_threshold=cv2.bitwise_not(threshold_img)
plt.subplot(335)
plt.imshow(inv_threshold)
plt.title("INV_threshold")


bg_mask=cv2.bitwise_and(required_bg,required_bg,mask=threshold_img)
plt.subplot(336)
plt.imshow(bg_mask)
plt.title("bg_mask")


front_mask=cv2.bitwise_and(coca,coca,mask=inv_threshold)
plt.subplot(337)
plt.imshow(front_mask)
plt.title("front_mask")

front_on_back=cv2.add(front_mask,bg_mask)
plt.subplot(338)
plt.imshow(front_on_back)
plt.title("front_On_back")


plt.show()