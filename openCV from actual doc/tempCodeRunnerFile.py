import cv2

def create_tracker():
    """Try the most accurate trackers first, falling back across OpenCV versions."""
    candidates = [
        ("CSRT", lambda: cv2.legacy.TrackerCSRT_create()),
        ("CSRT", lambda: cv2.TrackerCSRT_create()),
        ("KCF",  lambda: cv2.legacy.TrackerKCF_create()),
        ("KCF",  lambda: cv2.TrackerKCF_create()),
        ("MIL",  lambda: cv2.TrackerMIL_create()),
    ]
    for name, factory in candidates:
        try:
            return name, factory()
        except AttributeError:
            continue
    raise RuntimeError("No tracker available. Try: pip install opencv-contrib-python")

def select_target(frame):
    """Let the user draw a box. Press ENTER/SPACE to confirm, C to cancel."""
    bbox = cv2.selectROI("Select object", frame, fromCenter=False, showCrosshair=True)
    cv2.destroyWindow("Select object")
    return bbox  # (x, y, w, h); w or h == 0 if cancelled

# Use 0 for webcam, or a path like "video.mp4"
cap = cv2.VideoCapture(0)
ok, frame = cap.read()
if not ok:
    raise SystemExit("Could not read from video source")

bbox = select_target(frame)
if bbox[2] == 0 or bbox[3] == 0:
    raise SystemExit("No object selected")

name, tracker = create_tracker()
tracker.init(frame, bbox)

while True:
    ok, frame = cap.read()
    if not ok:
        break

    timer = cv2.getTickCount()
    found, bbox = tracker.update(frame)
    fps = cv2.getTickFrequency() / (cv2.getTickCount() - timer)

    if found:
        x, y, w, h = map(int, bbox)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        # Center point of the tracked object
        cv2.circle(frame, (x + w // 2, y + h // 2), 3, (0, 0, 255), -1)
        cv2.putText(frame, f"{name} tracking", (x, y - 8),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    else:
        cv2.putText(frame, "Tracking lost - press R to reselect", (20, 60),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

    cv2.putText(frame, f"FPS: {int(fps)}", (20, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
    cv2.imshow("Tracking", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break
    if key == ord("r"):  # reselect the target at any time
        bbox = select_target(frame)
        if bbox[2] > 0 and bbox[3] > 0:
            name, tracker = create_tracker()
            tracker.init(frame, bbox)

cap.release()
cv2.destroyAllWindows()