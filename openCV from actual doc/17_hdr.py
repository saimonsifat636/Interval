# Import Libraries
import os
import cv2
import numpy as np
import matplotlib.pyplot as plt

from zipfile import ZipFile
from urllib.request import urlretrieve


#download materials:
# def download_and_unzip(url, save_path):
#     print(f"Downloading and extracting assests....", end="")

#     # Downloading zip file using urllib package.
#     urlretrieve(url, save_path)

#     try:
#         # Extracting zip file using the zipfile package.
#         with ZipFile(save_path) as z:
#             # Extract ZIP file contents in the same directory.
#             z.extractall(os.path.split(save_path)[0])

#         print("Done")

#     except Exception as e:
#         print("\nInvalid file.", e)
# URL = r"https://www.dropbox.com/s/qa1hsyxt66pvj02/opencv_bootcamp_assets_NB10.zip?dl=1"

# asset_zip_path = os.path.join(os.getcwd(), "opencv_bootcamp_assets_NB10.zip")

# # Download if assest ZIP does not exists.
# if not os.path.exists(asset_zip_path):
#     download_and_unzip(URL, asset_zip_path)
    
    
    
    
    
    
#main code : 

def readImageandtime():
    filenames=["img_0.033.jpg", "img_0.25.jpg", "img_2.5.jpg", "img_15.jpg"]
    times=np.array([1 / 30.0, 0.25, 2.5, 15.0], dtype=np.float32)
    images=[]
    for files in filenames:
        img=cv2.imread(files)
        images.append(img)
    return images,times



images, time= readImageandtime()

#aling image:  ->   we will use createalingMTB()     MTB->midean threashold bitmap
alignMTB=cv2.createAlignMTB()
alignMTB.process(images,images)

#tep 3: Estimate Camera Response Function:
calibrateDEVEBEC=cv2.createCalibrateDebevec()
responseDEVEBEC=calibrateDEVEBEC.process(images,time)

#plot crf:
x=np.arange(256)
y=np.squeeze(responseDEVEBEC)
plt.figure(figsize=(60,60))
plt.title("Devebec inverse CRF",fontsize=24)
plt.xlabel("pixel ->",fontsize=24)
plt.ylabel("calibrated intensity ->",fontsize=24)
plt.xlim([0,255])
plt.grid()
plt.plot(x,y[:,0],"b",x,y[:,1],"g",x,y[:,2],"r")

mergeDevebec=cv2.createMergeDebevec()
hdrDevebec=mergeDevebec.process(images,time,responseDEVEBEC)

plt.figure(figsize=(50,50)) 
#tonemap: DRAGO
# Tonemap using Drago's method to obtain 24-bit color image
tonemapDrago = cv2.createTonemapDrago(1.0, 0.7)
ldrDrago = tonemapDrago.process(hdrDevebec)
ldrDrago = 3 * ldrDrago

# Saving image
cv2.imwrite("ldr-Drago.jpg", 255*ldrDrago)

# Plotting image
plt.figure(figsize=(20, 10));plt.imshow(np.clip(ldrDrago, 0, 1)[:,:,::-1]);plt.axis("off");




plt.figure(figsize=(50,50))
# Tonemap using Reinhard's method to obtain 24-bit color image
# 1. Tonemap অবজেক্ট তৈরি
tonemapReinhard = cv2.createTonemapReinhard(gamma=1.5, intensity=0, light_adapt=0, color_adapt=0)

# 2. HDR ছবি প্রসেস করা
ldrReinhard = tonemapReinhard.process(hdrDevebec)
# 3. সেভ এবং ডিসপ্লে করা (এখানে ৩ দিয়ে গুণ করার দরকার নেই)
ldrReinhard_8bit = np.clip(ldrReinhard * 255, 0, 255).astype(np.uint8)
cv2.imwrite("ldr-Reinhard.jpg", ldrReinhard_8bit)

plt.imshow(np.clip(ldrReinhard, 0, 1)[:, :, ::-1])
plt.axis("off")





plt.figure(figsize=(50,50))
# 1. Tonemap অবজেক্ট তৈরি
tonemapMantiuk = cv2.createTonemapMantiuk(gamma=2.2, scale=0.85, saturation=1.2)

# 2. HDR ছবি প্রসেস করা
ldrMantiuk = tonemapMantiuk.process(hdrDevebec)
ldrMantiuk = 3 * ldrMantiuk

# 3. NaN/Inf ভ্যালু পরিষ্কার করা (RuntimeWarning এড়াতে জরুরি)
ldrMantiuk = np.nan_to_num(ldrMantiuk, nan=0.0, posinf=1.0, neginf=0.0)

# 4. সেভ এবং ডিসপ্লে করা
ldrMantiuk_8bit = np.clip(ldrMantiuk * 255, 0, 255).astype(np.uint8)
cv2.imwrite("ldr-Mantiuk.jpg", ldrMantiuk_8bit)

plt.imshow(np.clip(ldrMantiuk, 0, 1)[:, :, ::-1])
plt.axis("off")

plt.show()