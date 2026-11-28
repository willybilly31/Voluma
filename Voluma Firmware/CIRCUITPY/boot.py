import usb_cdc
import usb_hid

# Keep the debug console separate from the data sent to the Windows mixer.
usb_cdc.enable(console=True, data=True)
usb_hid.enable((usb_hid.Device.KEYBOARD, usb_hid.Device.CONSUMER_CONTROL))
