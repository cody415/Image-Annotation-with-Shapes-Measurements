import cv2
import matplotlib.pyplot as plt 

image=cv2.imread("girl.jpg")
img_rgb=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
h,w,c=img_rgb.shape

rect_w,rect_h=100,100

cv2.rectangle(img_rgb,(20,20),((20+rect_w),(20+rect_h)),(255,0,0),3)

plt.imshow(img_rgb)
plt.show()

