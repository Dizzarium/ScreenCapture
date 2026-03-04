import numpy as np
from time import time
import win32gui
import win32ui
import win32con
import pygetwindow
import pyautogui

class WindowCapture:

  w = 0
  h = 0
  hwnd = None
  cropped_x = 0
  cropped_y = 0

  def __init__(self, window_name=None):

    if window_name is None:
      self.hwnd = win32gui.GetDesktopWindow()
    else:
      self.hwnd = win32gui.FindWindow(None, window_name)
      if not self.hwnd:
        raise Exception(f'Window not found {window_name}')
    
    window_reqt = win32gui.GetWindowRect(self.hwnd)
    self.w = window_reqt[2] - window_reqt[0]
    self.h = window_reqt[3] - window_reqt[1]

    border_pixels = 10  # <-- Change this
    titlebar_pixels = 50  # <-- Change this
    self.w = self.w - border_pixels  # <-- Change this
    self.h = self.h - titlebar_pixels - border_pixels
    print(self.w, self.h)
    self.cropped_x = border_pixels-3
    self.cropped_y = titlebar_pixels
    
  def window_capture(self):

    wDC = win32gui.GetWindowDC(self.hwnd)
    dcObj = win32ui.CreateDCFromHandle(wDC)
    cDC=dcObj.CreateCompatibleDC()
    dataBitMap = win32ui.CreateBitmap()
    dataBitMap.CreateCompatibleBitmap(dcObj, self.w, self.h)
    cDC.SelectObject(dataBitMap)
    cDC.BitBlt((0, 0),(self.w, self.h) , dcObj, (self.cropped_x, self.cropped_y), win32con.SRCCOPY)

    signedIntsArray = dataBitMap.GetBitmapBits(True)
    img = np.fromstring(signedIntsArray, dtype='uint8')
    img.shape = (self.h, self.w, 4)

    # Free Resources
    dcObj.DeleteDC()
    cDC.DeleteDC()
    win32gui.ReleaseDC(self.hwnd, wDC)
    win32gui.DeleteObject(dataBitMap.GetHandle())

    img = img[..., :3]
    img = np.ascontiguousarray(img)
    return img