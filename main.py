from ultralytics import YOLO
import cv2
import winsound
from datetime import datetime
import numpy as np

# -----------------------------
# LOAD MODEL 
# -----------------------------
model = YOLO("runs/detect/train3/weights/best.pt")

cap = cv2.VideoCapture(0)

# -----------------------------
# ZONES
# -----------------------------
HIGH_ZONE = (150, 100, 500, 400)
MEDIUM_ZONE = (50, 50, 600, 450)

# -----------------------------
# MEMORY
# -----------------------------
person_time = {}
prev_position = {}
alert_ids = set()

# -----------------------------
# HEATMAP
# -----------------------------
heatmap = np.zeros((480, 640), dtype=np.float32)

while True:
    ret, frame = cap.read()
    if not ret:
        print("Camera error 🚨")
        break

    frame = cv2.resize(frame, (640, 480))

    results = model.track(frame, persist=True)

    hx1, hy1, hx2, hy2 = HIGH_ZONE
    mx1, my1, mx2, my2 = MEDIUM_ZONE

    # Draw zones
    cv2.rectangle(frame, (mx1, my1), (mx2, my2), (0,255,255), 2)
    cv2.putText(frame, "MEDIUM ZONE", (mx1, my1-10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,255), 2)

    cv2.rectangle(frame, (hx1, hy1), (hx2, hy2), (0,0,255), 2)
    cv2.putText(frame, "HIGH ZONE", (hx1, hy1-10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,0,255), 2)

    for r in results:
        if r.boxes.id is None:
            continue

        ids = r.boxes.id.int().cpu().tolist()

        for box, id in zip(r.boxes, ids):
            cls = int(box.cls[0])
            label = model.names[cls]

            if label != "person":
                continue

            x_min, y_min, x_max, y_max = map(int, box.xyxy[0])

            # Draw person box
            cv2.rectangle(frame, (x_min, y_min), (x_max, y_max), (0,255,0), 2)

            # Center
            cx = (x_min + x_max) // 2
            cy = (y_min + y_max) // 2

            # -----------------------------
            # HEATMAP UPDATE
            # -----------------------------
            if 0 <= cy < 480 and 0 <= cx < 640:
                heatmap[cy, cx] += 1

            # -----------------------------
            # THREAT SCORING
            # -----------------------------
            threat_score = 0
            zone = "SAFE"

            # Zone check
            if hx1 < cx < hx2 and hy1 < cy < hy2:
                threat_score += 4
                zone = "HIGH"
            elif mx1 < cx < mx2 and my1 < cy < my2:
                threat_score += 2
                zone = "MEDIUM"

            # Loitering
            if id not in person_time:
                person_time[id] = 0
            person_time[id] += 1

            if person_time[id] > 80:
                threat_score += 2

            # Speed
            if id in prev_position:
                speed = abs(prev_position[id] - cx)
                if speed > 30:
                    threat_score += 3

            prev_position[id] = cx

            # -----------------------------
            # FINAL THREAT LEVEL
            # -----------------------------
            if threat_score >= 7:
                threat = "CRITICAL 🚨"
                color = (0,0,255)
            elif threat_score >= 4:
                threat = "HIGH ⚠️"
                color = (0,165,255)
            elif threat_score >= 2:
                threat = "MEDIUM ⚠️"
                color = (0,255,255)
            else:
                threat = "LOW"
                color = (0,255,0)

            # Display
            cv2.putText(frame, f"ID:{id} {threat} ({threat_score})",
                        (x_min, y_min-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

            # -----------------------------
            # ALERT SYSTEM
            # -----------------------------
            if threat in ["HIGH ⚠️", "CRITICAL 🚨"]:
                if id not in alert_ids:
                    alert_ids.add(id)

                    print(f"🚨 ALERT: {threat} | ID:{id}")

                    winsound.Beep(1000, 500)

                    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
                    filename = f"intrusion_{id}_{timestamp}.jpg"
                    cv2.imwrite(filename, frame)

                    with open("log.txt", "a", encoding="utf-8") as f:
                        f.write(f"{timestamp} | ID:{id} | {threat} | Score:{threat_score} | Zone:{zone}\n")

    # -----------------------------
    # HEATMAP DISPLAY
    # -----------------------------
    heatmap_blur = cv2.GaussianBlur(heatmap, (15, 15), 0)

    heatmap_img = cv2.applyColorMap(
        cv2.normalize(heatmap_blur, None, 0, 255, cv2.NORM_MINMAX).astype('uint8'),
        cv2.COLORMAP_JET
    )

    overlay = cv2.addWeighted(frame, 0.7, heatmap_img, 0.3, 0)

    cv2.imshow("MILITARY AI SURVEILLANCE", frame)
    cv2.imshow("HEATMAP", heatmap_img)
    cv2.imshow("HEATMAP OVERLAY", overlay)

    # Exit on ESC
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()