import cv2
import numpy as np

def process(frame):
    rect_size = 50
    h_sensivity = 30
    s_h = 255
    v_h = 255
    s_l = 50
    v_l = 50
    width, height, channels = frame.shape
    start_point = (int(height/2 - rect_size/2), int(width/2 - rect_size/2))
    end_point = (int(height/2 + rect_size/2), int(width/2 + rect_size/2))
    green_lower = np.array([h_sensivity, s_l, v_l])
    color = (255, 0, 0)
    thickness = 1
    rect = cv2.rectangle(frame, start_point, end_point, color, thickness)

    hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    green_upper = np.array([60 + h_sensivity, s_h, v_h])
    green_lower = np.array([60 - h_sensivity, s_l, v_l])
    mask_frame = hsv_frame[start_point[1]:end_point[1] + 1, start_point[0]:end_point[0] + 1]
    mask_green = cv2.inRange(mask_frame, green_lower, green_upper)

    green_rate = np.count_nonzero(mask_green)/(rect_size*rect_size)

    org = end_point
    font = cv2.FONT_HERSHEY_SIMPLEX
    fontScale = 0.7
	
    if green_rate > 0.8:
        text = cv2.putText(rect, ' green ', org, font, fontScale, color, thickness, cv2.LINE_AA)
    else:
        text = cv2.putText(rect, ' not green ', org, font, fontScale, color, thickness, cv2.LINE_AA)

    return rect

print('Press 4 to Quit the Application\n')

cap = cv2.VideoCapture(0)

while(cap.isOpened()):
    #Take each Frame
    ret, frame = cap.read()
    #Flip Video vertically (180 Degrees)
    frame = cv2.flip(frame, 180)

    # Show video
    cv2.imshow('Cam', process(frame))

    # Exit if "ESC" is pressed
    k = cv2.waitKey(30) & 0xFF
    if k == 27 : #ord 4
        #Quit
        print ('Good Bye!')
        break
