import cv2
import sys

# -----------------------------
# 1. Load the video
# -----------------------------
video_path = r"C:\Interval\openCV from actual doc\1130-143368887_medium.mp4"
video = cv2.VideoCapture(video_path)

if not video.isOpened():
    print("Error: Could not open video")
    sys.exit()

# Read the first frame
success, frame = video.read()
if not success:
    print("Error: Could not read the first frame")
    sys.exit()

# -----------------------------
# 2. Define the initial bounding box
#    Format: (x, y, width, height)
# -----------------------------
# You can change these values according to your video
bbox = (1300, 405, 160, 120)

# Draw the box on the first frame to check
(x, y, w, h) = [int(v) for v in bbox]
cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
cv2.imshow("First Frame - Check Bounding Box", frame)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -----------------------------
# 3. Create the tracker
# -----------------------------
tracker = cv2.TrackerKCF.create()   # Simple and effective tracker

# Initialize the tracker with the first frame and bounding box
tracker.init(frame, bbox)

# -----------------------------
# 4. Prepare output video
# -----------------------------
width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = video.get(cv2.CAP_PROP_FPS)

output_path = "tracked_race_car.mp4"
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

# -----------------------------
# 5. Tracking loop
# -----------------------------
print("Tracking started... Press 'q' to quit early")

while True:
    success, frame = video.read()
    if not success:
        break   # End of video

    # Update the tracker
    success, bbox = tracker.update(frame)

    if success:
        # Tracking successful → draw the bounding box
        (x, y, w, h) = [int(v) for v in bbox]
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(frame, "Tracking", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
    else:
        # Tracking failed
        cv2.putText(frame, "Tracking Lost", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

    # Write the frame to output video
    out.write(frame)

    # Show the result
    cv2.imshow("Object Tracking", frame)

    # Press 'q' to stop
    if cv2.waitKey(30) & 0xFF == ord('q'):
        break

# -----------------------------
# 6. Clean up
# -----------------------------
video.release()
out.release()
cv2.destroyAllWindows()

print("Done! Output saved as:", output_path)