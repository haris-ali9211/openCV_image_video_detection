import cv2

# read webCamo
webCamp = cv2.VideoCapture(0)

# visualize image
while True:
    ret, frame = webCamp.read()

    cv2.imshow('frame', frame)
    if cv2.waitKey(40) & 0xFF == ord('q'):
        break

webCamp.release()
cv2.destroyAllWindows()
