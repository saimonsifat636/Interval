import cv2
import numpy as np
import matplotlib.pyplot as plt
#HERE WE ARE taking input the original form and the form that need to be allined.
original=cv2.imread("form.jpg",1)
reshaped=cv2.imread("C:\Interval\openCV from actual doc\scanned-form.jpg",1)
original1=cv2.cvtColor(original,cv2.COLOR_BGR2RGB)
reshaped=cv2.cvtColor(reshaped,cv2.COLOR_BGR2RGB)
plt.figure(figsize=(100,100))
plt.subplot(121)
plt.imshow(original1)
plt.title("original")

plt.subplot(122)
plt.imshow(reshaped)
plt.title("need to be reshaped!")



# from here we will try to find the keypoints and descriptions _>    Think of keypoints as corner points that are stable under image transformations   , descriptions is the distance from one to another key (in binary).

#1.  first we will convert the image to gray 
#2.  second we will set how many features we want through this ORB Feature Detector(এখানে আমরা ORB ব্যবহার করছি। ORB = Oriented FAST and Rotated BRIEF .  এটি একটি Feature Detection এবং Description Algorithm।) -------------->  orb = cv2.ORB_create(number of features)......... ---------->  orb.detectAndcompute(source,mask)   --- this will return keypoints and descriptors

img1=cv2.cvtColor(original1,cv2.COLOR_RGB2GRAY)
img2=cv2.cvtColor(reshaped,cv2.COLOR_RGB2GRAY)

orb=cv2.ORB_create(500)
keypoints1 , descriptors1 = orb.detectAndCompute(img1,None)
keypoints2 , descriptors2 = orb.detectAndCompute(img2,None)

#4.  -> keypoints display    ----->cv2.drawKeypoints(source, keypoint_list,image_size_array,color,flags)
img1_key_disp=cv2.drawKeypoints(img1, keypoints1,outImage=np.array([]),color=(255,0,40),flags=cv2.DESCRIPTOR_MATCHER_BRUTEFORCE_HAMMING)
img2_key_disp=cv2.drawKeypoints(img2, keypoints2,outImage=np.array([]),color=(255,0,40),flags=cv2.DESCRIPTOR_MATCHER_BRUTEFORCE_HAMMING)


plt.figure(figsize=(100,100))
plt.subplot(121)
plt.imshow(img1_key_disp)
plt.title("original")

plt.subplot(122)
plt.imshow(img2_key_disp)
plt.title("need to be reshaped!")


# match keypoints
matcher=cv2.DescriptorMatcher_create(cv2.DescriptorMatcher_BRUTEFORCE_HAMMING)
matches=list(matcher.match(descriptors1,descriptors2,None))
matches.sort(key=lambda x: x.distance, reverse=False)
good_match=int(len(matches)*0.1)
matches=matches[:good_match]
draw_matches=cv2.drawMatches(img1,keypoints1,img2, keypoints2,matches,None)

plt.figure(figsize=(100,100))
plt.imshow(draw_matches)
plt.title("key_matches")


points1= np.zeros((len(matches),2), dtype=np.float32)
points2= np.zeros((len(matches),2), dtype=np.float32)

for i , match in enumerate(matches):
    points1[i,:] = keypoints1[match.queryIdx].pt
    points2[i,:] = keypoints2[match.trainIdx].pt
    
h, mask = cv2.findHomography(points2,points1,cv2.RANSAC)

# Use homography to warp image
height, width, channels = original1.shape
im2_reg = cv2.warpPerspective(img2, h, (width, height))
plt.figure()
plt.subplot(121);plt.imshow(img1[:,::-1])  
plt.title("Original Form")
plt.subplot(122);plt.imshow(im2_reg[:,::-1])
plt.title("Scanned Form")
plt.show()