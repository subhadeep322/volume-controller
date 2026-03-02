import cv2
import mediapipe as mp
import requests
import math
import time
import threading


URL_UP = "macros vol_up"  # Replace with your actual MacroDroid webhook URL for volume up
URL_DOWN = "macros vol_down"  # Replace with your actual MacroDroid webhook URL for volume down


def trigger_webhook(url):
    try:
        requests.get(url, timeout=2)
    except Exception as e:
        print(f"Network error: {e}") 

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
cap = cv2.VideoCapture(0)

last_call = 0
cooldown = 1.0 

print("Starting Camera... Thumbs Up for UP, Pinch for DOWN. Press 'q' to quit.")

while cap.isOpened():
    success, img = cap.read()
    if not success: 
        break

    # Flip the image horizontally for a selfie-view display
    img = cv2.flip(img, 1)
    results = hands.process(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))

    if results.multi_hand_landmarks:
        for hand_lms in results.multi_hand_landmarks:
            lm = hand_lms.landmark
            h, w, _ = img.shape
            
            # --- Get Y coordinates to check if fingers are folded ---
            # Thumb tip (4) and joint (3)
            t_tip_y = lm[4].y
            t_ip_y = lm[3].y
            
            # Index tip (8) and knuckle (5)
            i_tip_y = lm[8].y
            i_mcp_y = lm[5].y
            
            # Middle tip (12) and knuckle (9)
            m_tip_y = lm[12].y
            m_mcp_y = lm[9].y
            
            # Pinky tip (20) and knuckle (17)
            p_tip_y = lm[20].y
            p_mcp_y = lm[17].y
            
            # --- Keep exact pixel coordinates for the Pinch ratio ---
            x1, y1 = int(lm[4].x * w), int(lm[4].y * h)
            x2, y2 = int(lm[8].x * w), int(lm[8].y * h)
            wx, wy = int(lm[0].x * w), int(lm[0].y * h)
            mx, my = int(lm[9].x * w), int(lm[9].y * h)

            # Calculate pinch ratio
            pinch_dist = math.hypot(x2 - x1, y2 - y1)
            palm_size = math.hypot(mx - wx, my - wy)
            ratio = pinch_dist / palm_size if palm_size > 0 else 0

            # --- GESTURE DEFINITIONS ---
            
            # A finger is folded if its tip is lower on the screen (higher Y value) than its knuckle
            fingers_folded = (i_tip_y > i_mcp_y) and (m_tip_y > m_mcp_y) and (p_tip_y > p_mcp_y)
            
            # Thumbs Up: Thumb pointing up AND other fingers folded
            is_thumbs_up = (t_tip_y < t_ip_y) and (t_tip_y < i_mcp_y) and fingers_folded

            # --- THE TRIGGER LOGIC ---
            if time.time() - last_call > cooldown:
                
                # Check for PINCH
                if ratio < 0.3: 
                    print("⬇️ Volume DOWN Triggered (Pinch)")
                    threading.Thread(target=trigger_webhook, args=(URL_DOWN,)).start()
                    last_call = time.time()
                
                # Check for THUMBS UP
                elif is_thumbs_up: 
                    print("👍 Volume UP Triggered (Thumbs Up)")
                    threading.Thread(target=trigger_webhook, args=(URL_UP,)).start()
                    last_call = time.time()

            # Draw lines and dots for visual feedback on the screen
            cv2.line(img, (x1, y1), (x2, y2), (255, 0, 255), 3)
            cv2.circle(img, (x1, y1), 10, (0, 255, 0), cv2.FILLED)
            cv2.circle(img, (x2, y2), 10, (0, 255, 0), cv2.FILLED)

    cv2.imshow("Gesture Remote", img)
    if cv2.waitKey(1) & 0xFF == ord('q'): 
        break

cap.release()
cv2.destroyAllWindows()