import cv2 as cv
import numpy as np
import os #import os model to finding different file name from folder

#img=cv.imread('imgg\download.jpg')
#re_img=cv.resize(img,(300,300))
# h=np.hstack((re_img,re_img)) #horizontal image increase
# v=np.vstack((re_img,re_img)) #vertical image increase
#***horizontal+vertical***
# h=np.hstack((re_img,re_img,re_img)) #horizontal image increase
# v=np.vstack((h,h)) # horizontal + vertical image increase
# cv.imshow('man',v)


#***slide show of images***---------------------------------------------------
# list_name=os.listdir(r"C:\Users\Azam corporation\computervision3\imgg")
# for name in list_name:
#     path="C:\\Users\\Azam corporation\\computervision3\\imgg"
#     img_name=path + "\\" + name
#     img=cv.imread(img_name)
#     img=cv.resize(img,(500,600))
#     cv.imshow('man',img)
#     cv.waitKey(0)
#-----------------------------------------------------------------------------
#i hour complete

cv.waitKey(0)
cv.destroyAllWindows()



