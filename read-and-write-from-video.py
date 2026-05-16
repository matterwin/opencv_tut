import numpy as np
import cv2 as cv
import os

def videoFromWebcam():
    cap = cv.VideoCapture(0)

    if not cap.isOpened():
        exit()

    while True:
        ret, frame = cap.read()
        if ret:
            cv.imshow('Webcam', frame)

        if cv.waitKey(1) == ord('q'):
            break

    cap.release()
    cv.destroyAllWindows()

def videoFromFile():
    root = os.getcwd()
    vidPath = os.path.join(root, 'videos/collapse_star.mp4')
    cap = cv.VideoCapture(vidPath)

    while cap.isOpened():
        ret, frame = cap.read()
        cv.imshow('video', frame)

        fps = cap.get(cv.CAP_PROP_FPS)
        delay = int(1000 / fps) if fps > 0 else 33

        if cv.waitKey(delay) == ord('q'):
            break

def writeVideoFromFile():
    cap = cv.VideoCapture(0)

    root = os.getcwd()
    outPath = os.path.join(root, 'videos/webcam-recording.avi')

    width = int(cap.get(cv.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv.CAP_PROP_FPS)

    if fps == 0 or fps is None:
        fps = 30.0

    fourcc = cv.VideoWriter_fourcc(*'XVID')
    out = cv.VideoWriter(outPath, fourcc, fps, (width, height))

    while True:
        ret, frame = cap.read()

        if not ret:
            print("Failed to read frame")
            break

        out.write(frame)
        cv.imshow('Webcam', frame)

        if cv.waitKey(1) == ord('q'):
            break

    cap.release()
    out.release()
    cv.destroyAllWindows()


if __name__ == '__main__':
    # videoFromWebcam()
    # videoFromFile()
    writeVideoFromFile()

