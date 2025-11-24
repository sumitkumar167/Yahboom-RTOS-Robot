from McLumk_Wheel_Sports import *
from Utils import current_milli_time, _angle_deg_from_errx
import RotatoSettings
import time

from Task import task
import config

class greenTask(task):
    def __init__(self, name = "RASPBOT-V2", quantTime = RotatoSettings.roundRobinQuant):
        super().__init__(name, 0, quantTime)
        self.IsActive = False
    
    def GreenAction(self, green_delta_value):
        self.setTimes(current_milli_time(), RotatoSettings.roundRobinQuant)

        lerp = float(abs(green_delta_value)) / float(config.FRAME_WIDTH / 2.0)
        B = config.ROTATE_SPEED_MIN
        A = config.ROTATE_SPEED_MAX
        speed = round((lerp * A) + ((1.0 - lerp) * B))
        
        print(f"GREEN DELTA VALUE IS {green_delta_value}")
        
        if green_delta_value < 0:
            rotate_left(speed)
        else:
            rotate_right(speed)
        
        # KEEP SPINNING for as long as it takes for the bot to turn and face the centroid
        curTime = current_milli_time()
        while curTime < self.endTime:
          curTime = current_milli_time()
          
          if abs(green_delta_value) < config.CAMERA_HDEADZONE_DEG:
            stop_robot()

        return
