import cv2
import numpy as np


def gstreamer_pipeline(
    capture_width=1280,
    capture_height=720,
    display_width=1280,
    display_height=720,
    framerate=30,
    flip_method=0,
):
    return (
        "nvarguscamerasrc ! "
        "video/x-raw(memory:NVMM), "
        "width=(int)%d, height=(int)%d, "
        "format=(string)NV12, framerate=(fraction)%d/1 ! "
        "nvvidconv flip-method=%d ! "
        "video/x-raw, width=(int)%d, height=(int)%d, format=(string)BGRx ! "
        "videoconvert ! "
        "video/x-raw, format=(string)BGR ! appsink max-buffers=1 drop=true"
        % (
            capture_width,
            capture_height,
            framerate,
            flip_method,
            display_width,
            display_height,
        )
    )



def sqColor(frame, color, start_point, end_point, color_name, rect_size):
    h_sensivity = 40
    flag = 0
    s_h = 255
    v_h = 255
    s_l = 50
    v_l = 50
    thickness = 1
    hsv_color = cv2.cvtColor(np.uint8([[[color[0], color[1], color[2]]]]), cv2.COLOR_BGR2HSV)[0][0]
    rect = cv2.rectangle(frame, start_point, end_point, color, thickness)
    hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    green_upper = np.array([hsv_color[0] + h_sensivity, s_h, v_h])
    green_lower = np.array([hsv_color[0] - h_sensivity, s_l, v_l])
    mask_frame = hsv_frame[start_point[1]:end_point[1] + 1, start_point[0]:end_point[0] + 1]
    mask_green = cv2.inRange(mask_frame, green_lower, green_upper)
    green_rate = np.count_nonzero(mask_green)/(rect_size*rect_size)

    org = end_point
    font = cv2.FONT_HERSHEY_SIMPLEX
    fontScale = 0.7
	
    if green_rate > 0.8:
        text = cv2.putText(rect, color_name, org, font, fontScale, color, thickness, cv2.LINE_AA)
        flag = 1
    else:
        text = cv2.putText(rect, " not" + color_name, org, font, fontScale, color, thickness, cv2.LINE_AA)
    
    return flag


def process(frame):
    rect_size = 50
    height, width, channels = frame.shape
    start_point_1 = (int(width/2 - rect_size/2), int(height/4 - rect_size/2))
    end_point_1 = (int(width/2 + rect_size/2), int(height/4 + rect_size/2))
    sq_red = sqColor(frame, (0, 0, 255), start_point_1, end_point_1, " red", rect_size) #BGR
    start_point_2 = (int(width/2 - rect_size/2), int(height/4 + rect_size/2 + 1))
    end_point_2 = (int(width/2 + rect_size/2), int(height/4 + 3*rect_size/2 + 1))
    # sq_green = sqColor(frame, (0, 255, 0), start_point_2, end_point_2, " green", rect_size)
    sq_green = sqColor(frame, (0, 0, 255), start_point_2, end_point_2, " red", rect_size)
    start_point_3 = (int(width/2 - rect_size/2), int(height/4 + 3*rect_size/2 + 2))
    end_point_3 = (int(width/2 + rect_size/2), int(height/4 + 5*rect_size/2 + 2))
    sq_blue = sqColor(frame, (255, 0, 0), start_point_3, end_point_3, " blue", rect_size)
    start_point_4 = (int(width/2 - rect_size/2), int(height/4 + 5*rect_size/2 + 2))
    end_point_4 = (int(width/2 + rect_size/2), int(height/4 + 7*rect_size/2 + 2))
    # sq_violet = sqColor(frame, (140, 0, 255), start_point_4, end_point_4, " violet", rect_size)
    sq_violet = sqColor(frame, (255, 0, 0), start_point_4, end_point_4, " blue", rect_size)

    if (sq_blue == 1 and sq_green == 1 and sq_red == 1 and sq_violet == 1):
        print("Yeeeeeeeees")

    return frame

print('Press 4 to Quit the Application\n')

print(gstreamer_pipeline(flip_method=4))
cap = cv2.VideoCapture(0)
cap = cv2.VideoCapture(gstreamer_pipeline(flip_method=4), cv2.CAP_GSTREAMER)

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
