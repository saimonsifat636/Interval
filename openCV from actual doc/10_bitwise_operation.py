import os 
import cv2
import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt

# here we will perform bitwise operation and here are the function of them :
# and -> this will print that portion that both of them have in common 
# or  -> if one have white then it will return white .
# xor -> if both have common then it will convert it to another .
# we use it mainly for image masking .

cir=cv2.imread("circle.jpg")
rec=cv2.imread("rectangle.jpg")

and_img=cv2.bitwise_and(cir,rec)
or_img=cv2.bitwise_or(cir,rec)
xor_img=cv2.bitwise_xor(cir,rec)
not_img=cv2.bitwise_not(cir)

plt.figure(figsize=(100,100))

plt.subplot(231)
plt.imshow(cir)
plt.title("cir")

plt.subplot(232)
plt.imshow(rec)
plt.title("rec")


plt.subplot(233)
plt.imshow(and_img)
plt.title("and")

plt.subplot(234)
plt.imshow(or_img)
plt.title("or")

plt.subplot(235)
plt.imshow(xor_img)
plt.title("xor")

plt.subplot(236)
plt.imshow(not_img)
plt.title("not")


plt.show()