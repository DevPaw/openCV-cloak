import cv2 as cv
import numpy as np

cam = cv.VideoCapture(0)
frameNo = 0
view_mode = 1   # 1 is cloak view, 2 is binary mask view

# setting up mask thresholds
lower1, upper1 = np.array([0, 0, 0]),   np.array([0, 0, 0])
lower2, upper2 = np.array([0, 0, 0]), np.array([0, 0, 0])

# setting up blank color-choose and trackbar frame
colorChooseFrame = np.zeros((70,320), dtype=np.uint8)
cv.namedWindow('Choose Color')
cv.imshow('Choose Color', colorChooseFrame)

trackbarFrame = np.full((100, 500, 3), (0,0,0), dtype=np.uint8)

# button coordinates
redBtn = [20,20,100,50]
greenBtn = [120,20,200,50]
customBtn = [220,20,300,50]
submitBtn = [185, 35, 315, 85]

# to check if the custom mode is clicked
custom = False

# to alternate every eye drop click assignment to lower or upper
lowerOrUpper = 0

def nothing(x):
    None

# making 3 cloak choices button Red/Geen/Custom
cv.rectangle(colorChooseFrame, (redBtn[0], redBtn[1]), (redBtn[2], redBtn[3]), (255,255,255), -1)
cv.putText(colorChooseFrame, 'Red', (40, 40), cv.FONT_HERSHEY_COMPLEX, 0.75, (0,0,0), 1)

cv.rectangle(colorChooseFrame, (greenBtn[0], greenBtn[1]), (greenBtn[2], greenBtn[3]), (255,255,255), -1)
cv.putText(colorChooseFrame, 'Green', (130, 40), cv.FONT_HERSHEY_COMPLEX, 0.75, (0,0,0), 1)

cv.rectangle(colorChooseFrame, (customBtn[0], customBtn[1]), (customBtn[2], customBtn[3]), (255,255,255), -1)
cv.putText(colorChooseFrame, 'Custom', (222, 40), cv.FONT_HERSHEY_COMPLEX, 0.75, (0,0,0), 1)


def mouse_click_choose (event, x, y, flags, param):

    global lower1, lower2, upper1, upper2, trackbarFrame, custom

    if event == cv.EVENT_LBUTTONDOWN:
        if redBtn[0] <= x <= redBtn[2] and redBtn[1] <= y <= redBtn[3]:
            lower1, upper1 = np.array([0, 120, 160]),   np.array([10, 255, 255])
            lower2, upper2 = np.array([170, 120, 160]), np.array([179, 255, 255])
            cv.destroyWindow('Choose Color')
        elif greenBtn[0] <= x <= greenBtn[2] and greenBtn[1] <= y <= greenBtn[3]:
            lower1, upper1 = np.array([30, 60, 120]), np.array([120, 255, 255])
            lower2, upper2 = np.array([0, 0, 0]), np.array([0, 0, 0])
            cv.destroyWindow('Choose Color')
        elif customBtn[0] <= x <= customBtn[2] and customBtn[1] <= y <= customBtn[3]:
            custom = True
            cv.destroyWindow('Choose Color')
            cv.namedWindow('Trackbars')
            cv.imshow('Trackbars', trackbarFrame)

            cv.createTrackbar('H_min', 'Trackbars', 0, 179, nothing)
            cv.createTrackbar('S_min', 'Trackbars', 0, 255, nothing)
            cv.createTrackbar('V_min', 'Trackbars', 0, 255, nothing)
            cv.createTrackbar('H_max', 'Trackbars', 0, 179, nothing)
            cv.createTrackbar('S_max', 'Trackbars', 0, 255, nothing)
            cv.createTrackbar('V_max', 'Trackbars', 0, 255, nothing)

            cv.rectangle(trackbarFrame, (submitBtn[0], submitBtn[1]), (submitBtn[2], submitBtn[3]), (255,255,255), -1)
            cv.putText(trackbarFrame, 'Submit', (212,65), cv.FONT_HERSHEY_COMPLEX, 0.75, (0,0,0), 1)
            
            global mouse_click_submit

            def mouse_click_submit(event, x, y, flags, param):
                
                h_min = cv.getTrackbarPos('H_min', 'Trackbars')
                h_max = cv.getTrackbarPos('H_max', 'Trackbars')
                s_min = cv.getTrackbarPos('S_min', 'Trackbars')
                s_max = cv.getTrackbarPos('S_max', 'Trackbars')
                v_min = cv.getTrackbarPos('V_min', 'Trackbars')
                v_max = cv.getTrackbarPos('V_max', 'Trackbars')

                global trackbarFrame, lower1, lower2, upper1, upper2, lowerOrUpper

                def colorPicker(event, x, y, flags, param):

                    global lowerOrUpper, lower1, upper1, h_min, s_min, v_min, h_max, s_max, v_max

                    if event == cv.EVENT_LBUTTONDOWN:
                        if lowerOrUpper%2 == 0:
                            lower1 = hsvFrame[y,x].astype(np.int64)
                            h_min = cv.setTrackbarPos('H_min', 'Trackbars', hsvFrame[y,x,0])
                            s_min = cv.setTrackbarPos('S_min', 'Trackbars', hsvFrame[y,x,1])
                            v_min = cv.setTrackbarPos('V_min', 'Trackbars', hsvFrame[y,x,2])

                        else:
                            upper1 = hsvFrame[y,x].astype(np.int64)
                            h_max = cv.setTrackbarPos('H_max', 'Trackbars', hsvFrame[y,x,0])
                            s_max = cv.setTrackbarPos('S_max', 'Trackbars', hsvFrame[y,x,1])
                            v_max = cv.setTrackbarPos('V_max', 'Trackbars', hsvFrame[y,x,2])
                        lowerOrUpper += 1       

                if event == cv.EVENT_LBUTTONDOWN:
                    if submitBtn[0] <= x <= submitBtn[2] and submitBtn[1] <= y <= submitBtn[3]:
                        # reset the alternating decider
                        lowerOrUpper = 0
                        
                        lower1, upper1 = np.array([h_min, s_min, v_min]), np.array([h_max, s_max, v_max])
                        lower2, upper2 = np.array([0,0,0]), np.array([0,0,0])

                cv.namedWindow('Output')
                cv.setMouseCallback('Output', colorPicker)

            cv.imshow('Trackbars', trackbarFrame)
            cv.setMouseCallback('Trackbars', mouse_click_submit)
                       

cv.imshow('Choose Color', colorChooseFrame)
cv.setMouseCallback('Choose Color', mouse_click_choose)


while True:

    # for showing the eye-dropped colors in the trackbar frame
    lower1_hsv = lower1.copy()         
    lower1_bgr = cv.cvtColor(np.uint8([[lower1]]), cv.COLOR_HSV2BGR)[0][0]
    upper1_hsv = upper1.copy()          
    upper1_bgr = cv.cvtColor(np.uint8([[upper1]]), cv.COLOR_HSV2BGR)[0][0]
    trackbarFrame[:, :250] = lower1_bgr
    trackbarFrame[:, 250:] = upper1_bgr

    # creating submit button only after custom color cloak is chosen
    if custom:
        cv.rectangle(trackbarFrame, (submitBtn[0], submitBtn[1]), (submitBtn[2], submitBtn[3]), (255,255,255), -1)
        cv.putText(trackbarFrame, 'Submit', (212,65), cv.FONT_HERSHEY_COMPLEX, 0.75, (0,0,0), 1)
        cv.imshow( 'Trackbars', trackbarFrame)

    ret, frame = cam.read()
    if not ret:
        break
    frameNo += 1

    frame = cv.flip(frame, 1)
    # blurring the frame first to improve quality of mask edges
    blurFrame = cv.GaussianBlur(frame, (7,7), 0)
    hsvFrame = cv.cvtColor(blurFrame, cv.COLOR_BGR2HSV)


    # capturing the 90th frame i.e the frame after 3 seconds 
    if frameNo == 90:
        bgImage = frame.copy()
    elif frameNo > 90:
        if cv.waitKey(1) & 0xFF==ord('b'):
            bgImage = frame.copy()
            print('New background set')

        mask1 = cv.inRange(hsvFrame, lower1, upper1)
        mask2 = cv.inRange(hsvFrame, lower2, upper2)
        mask = cv.bitwise_or(mask1, mask2)

        # elliptical kernel to have smoother curve finish
        kernel1 = cv.getStructuringElement(cv.MORPH_ELLIPSE, (3,3))
        # MORPH_OPEN -> erode small specs then dilate such that the cloak doesnt get eroded near the edge accidentally
        mask = cv.morphologyEx(mask, cv.MORPH_OPEN, kernel1)

        # listing contours which are external boundaries of objects only, ignoring small inner ones
        contours, heirarchies = cv.findContours(mask, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)
        clean = np.zeros_like(mask)
        c, cx, cy = None, None, None
        if contours:
            # finding only the biggest contour on the basis of contour area such that smaller detected colours are not conidered 
            c = max(contours, key=cv.contourArea)
            # ignoring any detected contour which have less than 500 area, so that contours like skin / lips are not detected
            if cv.contourArea(c) > 500:              
                cv.drawContours(clean, [c], -1, 255, -1) # -1 thickness means it fills in the shape (mask)

                # fetching coordinates for centroid
                M = cv.moments(c)
                if M['m00'] != 0:                 
                    cx = int(M['m10'] / M['m00'])   # sum of all x coordinates inside the contour
                    cy = int(M['m01'] / M['m00'])   # sum of all y coordinates inside the contour

        mask = clean

        # increase mask size to remove the edges of cloak
        kernel2 = cv.getStructuringElement(cv.MORPH_ELLIPSE, (5,5))
        mask = cv.dilate(mask, kernel2, iterations=3)
        # blurring out the edges so that the drop isnt 0 -> 255 rather its a black and white gradient, then dividing by 255 to get a fractional value
        soft = cv.GaussianBlur(mask, (15,15), 0).astype(np.float32) / 255.0
        # to make it a 3 axes array
        soft = soft[..., None]
        # multiplying the alpha to make a gradient between background and mask
        final = (bgImage * soft + frame * (1 - soft)).astype(np.uint8)

        percentage = np.count_nonzero(mask)*100// mask.size
        percentage = str(percentage) + '%'

        text = cv.putText(final, percentage, (frame.shape[1]//2, 50), cv.FONT_HERSHEY_COMPLEX, 0.75, (0,255,0), 2)

        # drawing the contour and centroid on final frame (added after video was shot   )
        if cx is not None:
            cv.drawContours(final, [c], -1, (0,255,0), 2)
            cv.circle(final, (cx, cy), 5, (0, 255, 0), -1)

        if view_mode == 1:
            cv.imshow('Output', final)
        else:
            cv.imshow('Output', mask)


        key = cv.waitKey(30) & 0xFF         
        if key == ord('q'):
            break
        elif key == ord('1'):
            view_mode = 1
        elif key == ord('2'):
            view_mode = 2


cam.release()
cv.destroyAllWindows()