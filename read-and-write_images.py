import cv2 as cv
import os
import matplotlib.pyplot as plt
import numpy as np

def readImage():
    root = os.getcwd()
    imgPath = os.path.join(root, 'images/jarvis.webp')
    img = cv.imread(imgPath)
    cv.imshow('img', img)
    cv.waitKey(0)


def writeImage():
    root = os.getcwd()
    imgPath = os.path.join(root, 'images/jarvis.webp')
    img = cv.imread(imgPath)
    outPath = os.path.join(root, 'images/outjarvis.webp')
    cv.imwrite(outPath, img)


if __name__ == '__main__':
    # readImage()
    writeImage()
