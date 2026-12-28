import cv2
import numpy as np

COLORS = [(0, 255, 0), (255, 0, 0), (0, 0, 255), (0, 255, 255),
          (255, 0, 255), (255, 255, 0), (0, 165, 255), (128, 0, 128)]
TILE = 160        # size of each tile in the grid window
GRID_COLS = 3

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

def select_targets(frame, title="Select objects"):
    """Draw boxes one after another. ENTER/SPACE confirms each box, ESC finishes."""
    boxes = cv2.selectROIs(title, frame, fromCenter=False, showCrosshair=True)
    cv2.destroyWindow(title)
    return [tuple(map(int, b)) for b in boxes if b[2] > 0 and b[3] > 0]

def add_targets(frame, targets):
    for bbox in select_targets(frame):
        _, tracker = create_tracker()
        tracker.init(frame, bbox)
        targets.append({"tracker": tracker, "bbox": bbox, "found": True})

def build_grid(frame, targets):
    """Tile a zoomed crop of every tracked object into one grid image."""
    n = max(len(targets), 1)
    rows = (n + GRID_COLS - 1) // GRID_COLS
    grid = np.zeros((rows * TILE, GRID_COLS * TILE, 3), dtype=np.uint8)
    H, W = frame.shape[:2]

    for i, t in enumerate(targets):
        r, c = divmod(i, GRID_COLS)
        color = COLORS[i % len(COLORS)]
        x, y, w, h = t["bbox"]
        x0, y0 = max(x, 0), max(y, 0)
        x1, y1 = min(x + w, W), min(y + h, H)

        if t["found"] and x1 > x0 and y1 > y0:
            tile = cv2.resize(frame[y0:y1, x0:x1], (TILE, TILE))
        else:
            tile = np.zeros((TILE, TILE, 3), dtype=np.uint8)
            cv2.putText(tile, "LOST", (45, TILE // 2),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

        cv2.rectangle(tile, (0, 0), (TILE - 1, TILE - 1), color, 2)
        cv2.putText(tile, f"#{i + 1}", (6, 20),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
        grid[r * TILE:(r + 1) * TILE, c * TILE:(c + 1) * TILE] = tile
    return grid

# Use 0 for webcam, or a path like "video.mp4"
cap = cv2.VideoCapture(0)
ok, frame = cap.read()
if not ok:
    raise SystemExit("Could not read from video source")

targets = []
add_targets(frame, targets)
if not targets:
    raise SystemExit("No objects selected")

while True:
    ok, frame = cap.read()
    if not ok:
        break

    timer = cv2.getTickCount()
    clean = frame.copy()  # untouched copy for the grid crops

    for i, t in enumerate(targets):
        found, bbox = t["tracker"].update(frame)
        t["found"] = found
        color = COLORS[i % len(COLORS)]
        if found:
            t["bbox"] = tuple(map(int, bbox))
            x, y, w, h = t["bbox"]
            cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
            cv2.circle(frame, (x + w // 2, y + h // 2), 3, color, -1)
            cv2.putText(frame, f"#{i + 1}", (x, y - 8),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

    fps = cv2.getTickFrequency() / (cv2.getTickCount() - timer)
    lost = sum(not t["found"] for t in targets)
    cv2.putText(frame, f"FPS: {int(fps)}  Objects: {len(targets)}  Lost: {lost}",
                (20, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
    cv2.putText(frame, "A: add  R: reset all  Q: quit", (20, frame.shape[0] - 15),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

    cv2.imshow("Tracking", frame)
    cv2.imshow("Grid", build_grid(clean, targets))

    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break
    elif key == ord("a"):       # add more objects, keep existing ones
        add_targets(clean, targets)
    elif key == ord("r"):       # throw everything away and start over
        targets.clear()
        add_targets(clean, targets)

cap.release()
cv2.destroyAllWindows()