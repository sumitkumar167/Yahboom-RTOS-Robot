from McLumk_Wheel_Sports import *
from Utils import current_milli_time, _angle_deg_from_errx
import RotatoSettings
import time

from Task import task
import config

def IdleAction():
  endTime = current_milli_time() + RotatoSettings.roundRobinQuant
  curTime = current_milli_time()
  stop_robot()
  
  # KEEP SPINNING to keep the robot idle for some time
  while curTime < endTime:
    curTime = current_milli_time()
    pass
  
