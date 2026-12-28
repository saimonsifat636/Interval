import os 
import cv2
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

image=cv2.imread("img.png")
np.set_printoptions(threshold=np.inf)
plt.figure(figsize=(100,100))
plt.subplot(131)
plt.imshow(image[:,:,::-1])
print(image)
print(image.shape)
croped_img=image[200:500,100:615]
plt.subplot(132)
plt.imshow(croped_img[:,:,::-1])

resized_img = cv2.resize(croped_img, None, fx=2,fy=1)
plt.subplot(133)
plt.imshow(resized_img[:,:,::-1])
plt.show()