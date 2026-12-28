import cv2
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

image=cv2.imread("image.jpeg")
cv2.imshow("image",image)
converted_img=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
cv2.imshow("converted_img",converted_img)
cv2.imwrite("gray_img.png",converted_img)
cv2.waitKey(0)
cv2.destroyAllWindows()