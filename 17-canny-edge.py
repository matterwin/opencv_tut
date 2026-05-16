import cv2 as cv
import numpy as np
import os
import matplotlib.pyplot as plt

def callback():
    pass

def canny():
    root = os.getcwd()
    imgPath = os.path.join(root, 'images/cat.jpg')
    img = cv.imread(imgPath)

    h, w, _ = img.shape
    scale = 1/5
    height = int(h * scale)
    width = int(w * scale)

    img = cv.resize(img, (width, height), interpolation=cv.INTER_LINEAR)

    winName = 'canny'
    cv.namedWindow(winName)
    cv.createTrackbar('minThres', winName, 0, 255, callback)
    cv.createTrackbar('maxThres', winName, 0, 255, callback)

    while True:
        if cv.waitKey(1) == ord('q'):
            break 

        minThres = cv.getTrackbarPos('minThres', winName)
        maxThres = cv.getTrackbarPos('maxThres', winName)

        cannyEdge = cv.Canny(img, minThres, maxThres)
        cv.imshow(winName, cannyEdge)

    cv.destroyAllWindows()

if __name__ == '__main__':
    canny()
