import cv2 as cv
import os
import matplotlib.pyplot as plt

def imageResize():
    root = os.getcwd()
    imgPath = os.path.join(root, 'images/jarvis.webp')
    img = cv.imread(imgPath)
    img = cv.cvtColor(img, cv.COLOR_BGR2RGB)
    img = img[240:400, 700:920, :]

    h, w, _ = img.shape

    # scale = 1/4
    scale = 4

    interpMethods = [
        cv.INTER_AREA,
        cv.INTER_LINEAR, 
        cv.INTER_NEAREST,
        cv.INTER_CUBIC,
        cv.INTER_LANCZOS4
    ]

    interpTitle = ['area', 'linear', 'nearest', 'cubic', 'lanczos']
    interpTitle = ['lanczos']

    plt.figure()
    plt.subplot(2, 3, 1)
    plt.imshow(img)

    for i in range(len(interpMethods)):
        plt.subplot(2, 3, i + 2)
        imgResize = cv.resize(img, (int(w * scale), int(h * scale)), interpolation=interpMethods[i])
        plt.imshow(imgResize)
        plt.title(interpTitle[i])
    plt.show()


import os
import cv2 as cv
import matplotlib.pyplot as plt

def unblur():
    root = os.getcwd()
    imgPath = os.path.join(root, 'images/blurry.JPG')

    img = cv.imread(imgPath)

    if img is None:
        print("Failed to load image:", imgPath)
        return

    # OpenCV uses BGR → matplotlib uses RGB
    img_rgb = cv.cvtColor(img, cv.COLOR_BGR2RGB)

    blur = cv.GaussianBlur(img, (0, 0), 3)
    sharpened = cv.addWeighted(img, 1.5, blur, -0.5, 0)

    sharpened_rgb = cv.cvtColor(sharpened, cv.COLOR_BGR2RGB)

    # Plot side-by-side
    plt.figure(figsize=(10, 5))

    plt.subplot(1, 2, 1)
    plt.title("Original")
    plt.imshow(img_rgb)
    plt.axis("off")

    plt.subplot(1, 2, 2)
    plt.title("Sharpened")
    plt.imshow(sharpened_rgb)
    plt.axis("off")

    plt.show()
    
if __name__ == '__main__':
    # imageResize()
    unblur()
