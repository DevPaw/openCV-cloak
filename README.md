# openCV-cloak
Used OpenCV to make a project where, when a colour is chosen, the same colour brought in by the live webcam feed becomes invisible in real time

Features added:
1)	Core requirement: red colour box as cloak
- using an alpha blend (described below) to merge the frame and the mask-shaped background image on top of it.
- because of keeping one big contour which is filled in, I could keep the s and v bounds a bit looser to cover all portions of the cloak even with changing ambient lighting conditions.

Values adjustment: 
Kernel sizes: 
    - the first 7x7 blur reduces noise in the mask, at the cost of slight edge bleed, so I kept it small
    - MORPH_OPEN 3x3 ellipse kernel, small so that only little specs are handled, and the main cloak doesn’t get affected. Elliptical such that in case of cloth (in my case green) it handles curves smoothly instead of showing blocky edges in rectangular ones
    - cv.dilate 5x5 ellipse kernel, can't be too small or else it won’t dilate enough to cover the edge and can’t be too big or the mask seeps in surrounding pixels for no reason. 
    - 15x15 kernel for blurring of binary mask, such that edges are not hard but soften out in a proper gradient; if it was a smaller kernel then the softness wouldn’t have been there; a bigger one would’ve created a gradient way beyond the cloak
    
HSV values: as for the HSV values of green and red, I made a trial file where I opened an image (with the cloak in my hand ) and put a setMouseCallback function on mouse click such that whatever pixel it clicks, it prints its HSV values in the terminal; this is how I found what value to start from.

Area: the 500 area threshold for choosing the right contour was enough for the small spectacle box to get detected but way too big enough so that little skin shades/lips are not counted

2)	Noise cleanup:
- using a MORPH_ELLIPSE kernel instead of MORPH_RECT for a smoother finish to do a MORPH_OPEN operation, basically first erode to remove all the tiny random noise specs and then dilate such that the mask doesn’t get eroded near the edge
- second time doing only a dilate this time with a bigger kernel, that too with 3 iterations such that the mask goes a bit beyond the edge such that the darker edges are also counted in. That, when coupled with gradient blurring, gives a smooth edge

- Next step: I used Alpha Blending (AI taught me this); in this, I first blurred out the mask a bit so that the edges don’t go from 255 -> 0 but make a gradient. Then after converting the pixel values to float such that I can multiply it, I divide it by 255 to get a fractional value, this is the alpha factor.
- This factor multiplied by the background image + the 1-a factor on the feed image both add up to make the edges look like a smooth gradient.
- I used this method because I was using a hard mask (255 -> 0), which was not good at hiding the edges of the cloak fully.

3)	Contour tracking and percentage
- got a list of all ‘external’ only contours from cv.RETR_EXTERNAL, such that the folds in cloths inside the boundary don’t get counted as separate contours.
- then out of those, keeping only the biggest one based on area enclosed.
- also made sure that the area is greater than 500 so that small objects such as lips and skin which were near the range of my red box don’t get set as the mask
- then the contour we get, just fill it to remove any inner holes in the contour;	 that’s our mask

- percentage displayed on top in the middle, which is just (non-black pixels / total pixels) in the mask

- I missed out on the centroid finding part and ‘drawing’ contours before recording the video, so it is not visible in the video, but I added them later in the code using m = cv.moments(contour) functions, where m is a dictionary whose ‘m10’ key is sum of all x coordinates in mask, ‘m01’ is sum of all y coordinates and ‘m00’ is the area bounded by the contour. 
And drew the contour using cv.drawContours()

       
(output after drawing contours and centroid) 

4)	Runtime controls and colour selection
- by creating a window (‘Choose Colour’) to know which colour’s HSV values are to be taken. I chose single-channel with largest-contour filtering for noise rejection, and thus did not implement simultaneous colours. Thus I made them into individual separate windows.
- if two colours simultaneously were to be made, then that would require adding a red and green mask using cv.bitwise_or().
- clicking ‘b’ key anytime during the run would recapture the background, couldn’t show that in the  video because I couldn’t show how actually the background changed. 
- as shown in the video, in the live camera, pressing 1 showed the masked view and 2 would show the binary mask.

5)	Trackbars:
- if clicked on custom button, it will lead us to a trackbars window where you can set values of each parameter, only clicking submit there we can see the effect immediately.


6)	Eyedropper
- I went one step further and made it such that even on clicking any pixel on the feed output we directly get its pixel HSV value on the slide bars, for min and max both, WHILE also showing the user what the two colours look like in BGR. This is better because for any object in the feed, if I just click on it, I directly get its colour parameters in HSV, and after a few trackbar adjustments we can make cloak of any colour during a live run.
- The eyedropper clicks alternate: first click = sets min, second click sets max, then press submit to see the effect.
- If not satisfied, you can start adjusting the trackbars in the same run itself to get the desired perfect mask as shown in the video. 


