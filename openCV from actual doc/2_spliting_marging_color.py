import os
import cv2
import numpy as np
import matplotlib.pyplot as plt

from zipfile import ZipFile
from urllib.request import urlretrieve

from IPython.display import Image



image=cv2.imread("image.jpeg",1)
image=cv2.resize(image,(600,900))
print(image.shape)
b,g,r =cv2.split(image)
cv2.imshow("image",image)
plt.figure(figsize=[40,10])

plt.subplot(141); plt.imshow(r,cmap="gray"); plt.title("Red")
plt.subplot(142); plt.imshow(g,cmap="gray"); plt.title("Green")
plt.subplot(143); plt.imshow(b,cmap="gray"); plt.title("Blue")
marged_img=cv2.merge((b,g,r))
plt.subplot(144); plt.imshow(marged_img[:,:,::-1]) ; plt.title("Marged color")
plt.show()
cv2.waitKey(0)
cv2.destroyAllWindows()