import os
import cv2

# read image
videoPath = os.path.join(".", "Data", "video.mp4")
video = cv2.VideoCapture(videoPath)

# visualize image
ret = True
while ret:
    ret, frame = video.read()

    if ret:
        cv2.imshow('frame', frame)
        cv2.waitKey(40)

video.release()
cv2.destroyAllWindows()

