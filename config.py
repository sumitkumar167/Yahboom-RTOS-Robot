# Tunable parameters and constants for the RASPBOT-V2 project.

# Camera horizontal field of view
CAMERA_HFOV_DEG = 62.0
CAMERA_HDEADZONE_DEG = 3.0

# Spin calibration
SPIN_DEG_PER_SEC = 120.0

# Speed bounds used with the McLumk library
ROTATE_SPEED_MIN = 1
ROTATE_SPEED_MAX = 255
ROTATE_SPEED_DEFAULT = 100

# Safety: maximum program run time (seconds)
MAX_RUNTIME_S = 25

# Camera parameters
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

# Minimum pixels to consider a command "visible"
MIN_PIXELS_VISIBLE = 1200

# Vision: HSV thresholds for Green, Blue, Red (two ranges), tweak on hardware.
# Values are (H_low, S_low, V_low, H_high, S_high, V_high)
HSV_THRESHOLDS = {
    2: [(40, 70, 60, 85, 255, 255)], # green is 2
    3:  [(95, 80, 60, 135, 255, 255)], # blue is 3
    # Red wraps around HSV hue, so two ranges
    1:   [(0, 120, 70, 10, 255, 255), (170, 120, 70, 180, 255, 255)], #red is 1
}
