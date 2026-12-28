# Import Libraries
import os
import cv2
import math
import glob
import numpy as np
import matplotlib.pyplot as plt

imagefiles=glob.glob(f"boat{os.sep}*")
imagefiles.sort()

images=[]

for img_file in imagefiles:
    img=cv2.imread(img_file)
    img=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
    images.append(img)
    
num_img=len(images)
cols=3
rows=math.ceil(num_img/cols)
plt.figure(figsize=(50,50))
for i in range(0,num_img):
    plt.subplot(rows,cols,i+1)
    plt.axis("off")
    plt.imshow(images[i])

#stitch image
stitcher=cv2.Stitcher_create()
confirmation,panorama=stitcher.stitch(images)
if confirmation==0:
    plt.figure(figsize=(100,100))
    # panorama=cv2.cvtColor(panorama,cv2.COLOR_BGR2RGB)
    plt.axis("off")
    plt.imshow(panorama)
        
plt.show()