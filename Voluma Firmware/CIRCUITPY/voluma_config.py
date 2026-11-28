# Settings are in PCB order from top to bottom.

# Each pair is the raw reading at the quiet end and at the loud end.
# Valid readings are 0 to 1023. Swap a pair to reverse that slider.
SLIDER_CALIBRATION = (
    (1011, 12),  # RV1
    (1011, 12),  # RV2
    (1011, 12),  # RV3
)

CTRL = 0x01
SHIFT = 0x02
ALT = 0x04
WIN = 0x08

# A media action takes a consumer usage code.
# A keyboard action takes a modifier mask and a tuple of USB key codes.
BUTTON_ACTIONS = (
    ("media", 0x00CD),  # SW2: Play/pause
    ("media", 0x00B5),  # SW3: Next track
    ("keyboard", WIN | SHIFT, (0x16,)),  # SW4: Win+Shift+S
)

# Colors are (red, green, blue) on a scale of 0 to 255.
IDLE_COLOR = (0, 28, 65)
CONNECTED_COLOR = (0, 70, 20)
SLIDER_COLORS = ((18, 80, 255), (20, 225, 35), (255, 65, 8))
BUTTON_COLOR = (180, 8, 160)

# The Voluma PCB LED always runs. Enable this to mirror it on the XIAO.
MIRROR_XIAO_NEOPIXEL = False

# Show raw slider readings on the separate CircuitPython console.
PRINT_RAW_SLIDERS = False
