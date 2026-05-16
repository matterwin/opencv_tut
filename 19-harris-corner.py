import os
import cv2 as cv
import matplotlib.pyplot as plt
import numpy as np

def harrisconner():
    root = os.getcwd()
    imgPath = os.path.join(root, 'images/jarvis.webp')
    img = cv.imread(imgPath)
    imgRGB = cv.cvtColor(img, cv.COLOR_BGR2RGB)
    imgGray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
    imgGray = np.float32(imgGray)

    plt.figure()
    plt.subplot(131)
    plt.imshow(imgGray, cmap='gray')

    plt.subplot(132)
    blockSize = 5
    sobelSize = 3
    k = 0.04
    harris = cv.cornerHarris(imgGray, blockSize, sobelSize, k)

    plt.imshow(harris)

    plt.subplot(133)
    imgRGB[harris > 0.05 * harris.max()] = [255, 0, 0]
    plt.imshow(imgRGB)

    # detects corners

    plt.show()

if __name__ == '__main__':
    harrisconner()

