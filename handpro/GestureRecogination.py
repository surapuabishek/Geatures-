import cv2
import mediapipe as mp
import math
import pyautogui as py
import time
last_action_time=0
action_delay=1

prev_scroll_y = None
scroll_speed = 10

screen_w, screen_h = py.size()
prev_x, prev_y_cursor = 0, 0
smoothening = 5

pinch_threshold = 40
pinch_active = False


mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils  # draws hand lines


hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

cap = cv2.VideoCapture(0)

while True:
    ret,frame = cap.read()   #image capture
    if not ret:
        break
    frame = cv2.flip(frame,1)   #mirror image
    rgb = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)

    result = hands.process(rgb)   

    gesture = "show your hand "

    if result.multi_hand_landmarks:
        
        for hand_landmarks in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(
    frame,
    hand_landmarks,
    mp_hands.HAND_CONNECTIONS
)

        lm = hand_landmarks.landmark  #hand land marks
        
        thumb = lm[4].x < lm[3].x
        index = lm[8].y < lm[6].y
        middle = lm[12].y < lm[10].y
        ring = lm[16].y < lm[14].y
        pinky = lm[20].y < lm[18].y 

        fingers = [thumb,index,middle,ring,pinky]
        
    
            

                
        if fingers == [0,0,0,0,0]:

            thumb_x = int(lm[4].x * w)
            thumb_y = int(lm[4].y * h)
  
            index_x = int(lm[8].x * w)
            index_y = int(lm[8].y * h)

            distance = math.hypot(index_x - thumb_x, index_y - thumb_y)

            current_time = time.time()

            if distance < pinch_threshold:
                if current_time - last_action_time > action_delay:
                    py.click()
                    gesture = "CLICK"
                    last_action_time = current_time



        elif fingers == [0,1,1,0,0]:
                h, w, _ = frame.shape
                index_y = int(lm[8].y * h)
                middle_y = int(lm[12].y * h)
                avg_y = (index_y + middle_y) // 2

                if prev_scroll_y is not None:
                    diff = prev_scroll_y - avg_y

                    if abs(diff) > 5:
                        py.scroll(diff * scroll_speed)
                        gesture = "SCROLL"
                prev_scroll_y = avg_y

                if fingers != [0,1,1,0,0]:
                    prev_scroll_y = None
        elif fingers == [0,1,1,1,0]:
            current_time=time.time()
            if current_time-last_action_time > action_delay:
                py.hotkey('ctrl','R')
                gesture="refreshing"
                last_action_time=current_time            


        elif fingers == [1,0,0,0,1]:
            current_time=time.time()
            if current_time-last_action_time > action_delay:
                py.hotkey('alt','tab')
                gesture="changing"
                last_action_time=current_time



        elif fingers == [0,1,0,0,0]:

                h, w, _ = frame.shape    #cursor control

    
                x = int(lm[8].x * w)
                y = int(lm[8].y * h)


                screen_x = screen_w * lm[8].x
                screen_y = screen_h * lm[8].y

    # Smooth movement
                curr_x = prev_x + (screen_x - prev_x) / smoothening
                curr_y = prev_y_cursor + (screen_y - prev_y_cursor) / smoothening

                py.moveTo(curr_x, curr_y)

                prev_x, prev_y_cursor = curr_x, curr_y
                gesture = "CURSOR"
                if fingers != [0,1,0,0,0]:
                    prev_x, prev_y_cursor = py.position()
            


        
        elif not any (fingers):
            gesture = "SHOW YOU'RE HAND"
        else:
            gesture = "NOT FOUND"

    # Stylish Text Panel 

    h, w, _ = frame.shape

# Panel position (top center)
    panel_x1 = int(w/2) - 220
    panel_y1 = 20
    panel_x2 = int(w/2) + 220
    panel_y2 = 100

# Dark transparent panel
    overlay = frame.copy()
    cv2.rectangle(overlay, (panel_x1, panel_y1), (panel_x2, panel_y2), (0, 0, 0), -1)
    frame = cv2.addWeighted(overlay, 0.6, frame, 0.4, 0)

# Title
    cv2.putText(frame, "GESTURE", (panel_x1 + 140, panel_y1 + 30),
    cv2.FONT_HERSHEY_DUPLEX, 0.7, (180, 180, 180), 2)

# Gesture text (big)
    cv2.putText(frame, gesture.upper(), (panel_x1 + 40, panel_y1 + 75),
    cv2.FONT_HERSHEY_DUPLEX, 1.3, (0, 255, 150), 3)

    
    cv2.imshow("Gesture Recognition",frame)

    if cv2.waitKey(1) & 0XFF == 27:
        break

cap.release()
cv2.destroyAllWindows()