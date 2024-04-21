import os
import cv2

# read image
imagePath = os.path.join(".", "Data", "pic.jpg")
img = cv2.imread(imagePath)

# write image
cv2.imwrite(os.path.join(".", "Data", "pic_out.jpg"), img)

# visualize image
cv2.imshow('image', img)
cv2.waitKey(0)

