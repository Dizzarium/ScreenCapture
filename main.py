import cv2 as cv
from time import time
from windowcapture import WindowCapture

wincap = WindowCapture('Minecraft* Forge 1.20.1 - Singleplayer')

loop_time = time()
while True:
  screenshot = wincap.window_capture()

  cv.imshow('Computer Vision', screenshot)

  print(f"FPS {1 / (time()-loop_time)}") 
  loop_time = time()

  if cv.waitKey(1) == ord("q"):
    cv.destroyAllWindows()
    break


print("DONE")