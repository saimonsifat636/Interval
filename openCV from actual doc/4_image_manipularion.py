import cv2
import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt

image=cv2.imread("img.png",0)
np.set_printoptions(threshold=np.inf)
print(image)
cv2.imshow("image",image)
print(image.shape)
copied_img=image.copy()
copied_img[100:300,100:300]=200
cv2.imshow("image",copied_img)

cv2.waitKey(0)
cv2.destroyAllWindows()