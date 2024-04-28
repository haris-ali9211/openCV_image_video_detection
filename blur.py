import os
import cv2

imagePath = os.path.join(".", "Data", "freelancer.png")
img = cv2.imread(imagePath)

k_size = 7
image_Blur = cv2.blur(img, (k_size, k_size))
image_gaussianBlur = cv2.GaussianBlur(img, (k_size, k_size), 4)
image_mediumBlur = cv2.medianBlur(img,k_size)

cv2.imshow('image', img)
cv2.imshow('image_Blur', image_Blur)
cv2.imshow('image_gaussianBlur', image_gaussianBlur)
cv2.imshow('image_mediumBlur', image_mediumBlur)
cv2.waitKey(0)
