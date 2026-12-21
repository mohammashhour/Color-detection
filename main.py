import cv2 as cv
import numpy as np
from utils import get_limits
from PIL import Image

color = [0,255,0] #Green in BGR
camera = cv.VideoCapture(0)
while True:
    ret, frame = camera.read()

    HSVImage = cv.cvtColor(frame,cv.COLOR_BGR2HSV)

    lowerLimit, upperLimit = get_limits(color)

    mask = cv.inRange(HSVImage,lowerLimit,upperLimit)

    mask_ = Image.fromarray(mask)

    boundaryBox = mask_.getbbox()

    if boundaryBox is not None:
        x1,y1,x2,y2 = boundaryBox
        cv.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),3)

    cv.imshow("Camera View",frame)
    if cv.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv.destroyAllWindows() 