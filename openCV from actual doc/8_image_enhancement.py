import os 
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import cv2

imag=cv2.imread("img.png",1)
image=cv2.cvtColor(imag,cv2.COLOR_BGR2RGB)
value=np.ones(image.shape , dtype=image.dtype) *100

darker_image=cv2.subtract(image,value)
lighter_image=cv2.add(image,value)

plt.figure()
plt.subplot(241)
plt.imshow(image)
plt.title("original")

plt.subplot(242)
plt.imshow(darker_image)
plt.title("darker")

plt.subplot(243)
plt.imshow(lighter_image)
plt.title("lighter")


#    contrast adding 

inc_contrast=value*1.2
dec_contrast=value*0.8
inc_contrast_img=np.uint8(cv2.multiply(np.float64(image),inc_contrast))
dec_contrast_img=np.uint8(cv2.multiply(np.float64(image),dec_contrast))


plt.subplot(244)
plt.imshow(dec_contrast_img)
plt.title("darker contrast")

plt.subplot(245)
plt.imshow(inc_contrast_img)
plt.title("lighter contrast")



plt.show()