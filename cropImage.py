import os
import cv2

# read image
imagePath = os.path.join(".", "Data", "pic.jpg")
img = cv2.imread(imagePath)

cropImage = img[330:740, 320:840]

print("image size", img.shape)
print("resizeImage image size", cropImage.shape)

# visualize image
cv2.imshow('image', img)
cv2.imshow('cropImage', cropImage)
cv2.waitKey(0)
