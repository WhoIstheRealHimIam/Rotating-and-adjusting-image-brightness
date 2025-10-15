import numpy as np
import cv2
import matplotlib.pyplot as plt

image = cv2.imread('example.jpg')

rgbimg = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

(h,w) = image.shape[:2]
center = (w//2 , h//2)

rotated = cv2.getRotationMatrix2D(center, 45, 1)
img2 = cv2.warpAffine(image, rotated , (w,h))
image3 = cv2.cvtColor(img2 , cv2.COLOR_BGR2RGB)
plt.imshow(image3)
plt.title('Image r')
plt.show()

brightness = np.ones(image.shape , dtype="uint8") * 50

image4 = cv2.add(image, brightness)
final = cv2.cvtColor(image4 , cv2.COLOR_BGR2RGB)
plt.imshow(final)
plt.title('final image')
plt.show()