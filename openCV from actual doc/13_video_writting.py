import cv2
import sys
import matplotlib.pyplot as plt

source=r"C:\Interval\openCV from actual doc\17385853_1920_1080_25fps.mp4"
win_name=" camera preview "
cap=cv2.VideoCapture(source)
if not cap.isOpened():
    print("the file is not opened properly!!")

ret , frame =cap.read()
if ret:
    plt.imshow(frame)
    plt.show()
else : 
    print("error!!!")
    
    
video_width=int(cap.get(3))
video_height=int(cap.get(4))

avi_out=cv2.VideoWriter("output.avi",cv2.VideoWriter_fourcc("M", "J", "P", "G"),30,(video_width,video_height))
mp4_out=cv2.VideoWriter("output.mp4",cv2.VideoWriter_fourcc(*"mp4v"),30,(video_width,video_height))

while cap.isOpened():
    fet,frame=cap.read()
    if fet:
        avi_out.write(frame)
        mp4_out.write(frame)
    else: 
        break
    
avi_out.release(
)           
mp4_out.release()
cap.release()
cv2.destroyAllWindows()