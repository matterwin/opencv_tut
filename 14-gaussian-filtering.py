import cv2 as cv
import os
import numpy as np
import matplotlib.pyplot as plt

def callback():
    pass

def gaussianKernel(size, sigma):
    kernel = cv.getGaussianKernel(size, sigma)
    kernel = np.outer(kernel, kernel)
    return kernel

def gaussianfiltering():
    root = os.getcwd()
    imgPath = os.path.join(root, 'images/cat.jpg')
    img = cv.imread(imgPath)

    n = 51
    fig = plt.figure()
    plt.subplot(121)
    kernel = gaussianKernel(n, 8)
    plt.imshow(kernel)

    ax = fig.add_subplot(122, projection='3d')
    x = np.arange(0, n, 1)
    y = np.arange(0, n, 1)
    X, Y = np.meshgrid(x, y)
    ax.plot_surface(X, Y, kernel, cmap='viridis')

    plt.show()

    winName = 'gaus filter'
    cv.namedWindow(winName)
    cv.createTrackbar('sigma', winName, 1, 20, callback)
    h, w, _ = img.shape
    scale = 1/4
    width = int(w * scale)
    height = int(h * scale)
    img = cv.resize(img, (width, height))

    while True:
        if cv.waitKey(1) == ord('q'):
            break

        sigma = cv.getTrackbarPos('sigma', winName)
        imgFilter = cv.GaussianBlur(img, (n, n), sigma)

        cv.imshow(winName, imgFilter)

    cv.destroyAllWindows()

if __name__ == '__main__':
    gaussianfiltering()

