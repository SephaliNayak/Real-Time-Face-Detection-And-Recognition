# -*- coding: utf-8 -*-
"""
Created on Wed Aug 20 19:57:47 2025

@author: KIIT
"""

import cv2
cap=cv2.VideoCapture(0)

while True:
    ret,frame = cap.read()
    
    if ret ==False:
        continue
    cv2.imshow("video frame" , frame)
    
    key_passed = cv2.waitKey(1) & 0xFF
    
    if key_passed == ord('q'):
        break
    
cap.release()
cv2.destroyAllWindows()
