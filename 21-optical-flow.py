import cv2 as cv
import os 
import matplotlib.pyplot as plt
import numpy as np

def opt():
    root = os.getcwd()
    videoPath = os.path.join('images/cat.jpg')
    videoCapObj = cv.imread(imgPath, cv.IMREAD_GRAYSCALE)

    # lots of code
    # https://www.youtube.com/watch?v=TMqH2fYhxh0&t=8181s

if __name__ == '__main__':
    opt()

