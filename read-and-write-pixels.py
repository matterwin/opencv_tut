import cv2 as cv
import os
import matplotlib.pyplot as plt

def readAndWriteSinglePixel():
    root = os.getcwd()
    imgPath = os.path.join(root, 'images/jarvis.webp')

    img = cv.imread(imgPath)
    imgRGB = cv.cvtColor(img, cv.COLOR_BGR2RGB) 

    plt.figure()
    plt.imshow(imgRGB)
    plt.show()

    # note its (y, x)
    imgRGB[312, 844] = (255, 0, 0)

    plt.figure()
    plt.imshow(imgRGB)
    plt.show()

def readAndWritePixelRegion():
    root = os.getcwd()
    imgPath = os.path.join(root, 'images/jarvis.webp')

    img = cv.imread(imgPath)
    imgRGB = cv.cvtColor(img, cv.COLOR_BGR2RGB)

    plt.figure()
    plt.imshow(imgRGB)
    plt.show()

    eyeRegion = imgRGB[240:400, 700:920]

    dy = 400 - 240  # 160 (height / y)
    dx = 920 - 700  # 220 (width / x)

    startY = 238
    startX = 411

    imgRGB[startY:startY+dy, startX:startX+dx] = eyeRegion

    plt.figure()
    plt.imshow(imgRGB)
    plt.show()


if __name__ == '__main__':
    # readAndWriteSinglePixel()
    readAndWritePixelRegion()
