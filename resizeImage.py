import os
import cv2

# read image
imagePath = os.path.join(".", "Data", "pic.jpg")
img = cv2.imread(imagePath)
resizeImage = cv2.resize(img, (649,460))

print("image size", img.shape)
print("resizeImage image size", resizeImage.shape)

# visualize image
cv2.imshow('image', img)
cv2.imshow('resizeImage', resizeImage)
cv2.waitKey(0)

