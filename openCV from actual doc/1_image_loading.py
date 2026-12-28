import os
import cv2
import numpy as np
import matplotlib.pyplot as plt
from zipfile import ZipFile
from urllib.request import urlretrieve

from IPython.display import Image

image=cv2.imread("image.jpeg",0)   #=> openCV read image as .......BGR ........not..... RGB...... and 0-> gray, 1-> color , -1 -> no_change of picture.
print("print H and W : ",image.shape)    #=> this will give the row and col 
print("dataType of image : ", image.dtype)  #=> this will give the datatype for this 
print(image)  #=> print row matrix data
cv2.imshow("image1",image)  #=> print image
image2=cv2.imread("image.png",-1)
cv2.imshow("image2",image2)

cv2.waitKey(0)   #=> THIS will tell how much time we have (0 means , utill a key is pressed.)
cv2.destroyAllWindows()  #=> this will close all the windows 






def download_and_unzip(url, save_path):
    print(f"Downloading and extracting assests....", end="")

    # Downloading zip file using urllib package.
    urlretrieve(url, save_path)
    
    try:
        # Extracting zip file using the zipfile package.
        with ZipFile(save_path) as z:
            # Extract ZIP file contents in the same directory.
            z.extractall(os.path.split(save_path)[0])

        print("Done")

    except Exception as e:
        print("\nInvalid file.", e)