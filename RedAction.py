from McLumk_Wheel_Sports import *
from Utils import current_milli_time, _angle_deg_from_errx
import RotatoSettings
import time

from Task import task
import config


class redTask(task):
    def __init__(self, name = "RASPBOT-V2", quantTime = RotatoSettings.rot180Degree_time):
        super().__init__(name, 0, quantTime)
        self.IsActive = False

    def RedAction(self, red_delta_value):
        self.setTimes(current_milli_time(), RotatoSettings.rot180Degree_time)

        if not self.IsActive:
            self.IsActive = True
            self.StopSpinningTimestamp = current_milli_time() + RotatoSettings.rot180Degree_time

        # lerp = float(abs(red_delta_value)) / float(config.FRAME_WIDTH / 2.0)
        # B = RotatoSettings.rot180Degree_speed
        # A = config.ROTATE_SPEED_MAX
        # speed = round((lerp * A) + ((1.0 - lerp) * B))
        speed = RotatoSettings.rot180Degree_speed

        # print(f"RED DELTA VALUE IS {red_delta_value}")
        # print(f"Red action started...")
        rotate_left(speed)
         
        # KEEP SPINNING for as long as it takes for the bot to turn 180
        curTime = current_milli_time()
        while curTime < self.endTime:
          curTime = current_milli_time()
        
          # reached stop timestamp, so stop the robot
          if curTime > self.StopSpinningTimestamp: 
            break
        stop_robot()
        # print(f"Red action ended...")
        self.IsActive = False