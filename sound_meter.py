from RPLCD.i2c import CharLCD
from gpiozero import DigitalInputDevice
from gpiozero import PWMOutputDevice
import time

lcd = CharLCD(i2c_expander='PCF8574', address=0x27, port=1, cols=16, rows=2) # Change address, port, cols, and rows to match your LCD
sound_sensor = DigitalInputDevice(18, pull_up=True) #Change pin number to match yours
buzzer = PWMOutputDevice(19, active_high=False, frequency=1) #Change pin number to match your wiring. You could also change the frequency to change how the buzzer sounds.

# Tests the buzzer
buzzer.value = 0.5
time.sleep(0.5)
buzzer.off()

class SoundLevel:
  def __init__(self, lcd, buzzer):
    self.lcd = lcd
    self.buzzer = buzzer
    self.is_alerting = False
  def normal_slvl(self):
    # This function is called when the sound level is normal. It clears the LCD and displays a message indicating that the environment is quiet. It also sets the is_alert flag to False, indicating that there is no alert currently active.
    self.lcd.clear()
    self.lcd.write_string("It's quiet,\r\ntoo quiet...")
    self.is_alerting = False
  def alert_slvl(self):
    # This function is called when the sound level exceeds a certain threshold. It first checks if an alert is already active (is_alerting flag). If not, it sets the is_alerting flag to True, clears the LCD, and displays a message indicating that sound has been detected. It then flashes the LCD backlight and buzzes the buzzer for 3 seconds, followed by a 2-second pause before returning to the normal sound level state.
    if self.is_alerting:
      return
    self.is_alerting = True
    self.lcd.clear()
    self.lcd.write_string("Sound detected!")

    # Flashes and buzzes for 3 seconds
    for _ in range(3):
      self.lcd.backlight_enabled = False
      self.buzzer.value = 0.5
      time.sleep(0.5)
      self.lcd.backlight_enable = True
      self.buzzer.off()
      time.sleep(0.5)

    time.sleep(2)
    self.normal_slvl()
try:
  # Initialize the SoundLevel class and set up the sound sensor to trigger the alert_slvl method when activated. The program then enters an infinite loop, sleeping for 0.1 seconds in each iteration to keep the program running and responsive to sound events.
  sound_level = SoundLevel(lcd, buzzer)
  sound_level.normal_slvl()
  sound_sensor.when_activated = sound_level.alert_slvl

  while True:
    time.sleep(0.1)

except KeyboardInterrupt:
  # This block handles the cleanup when the program is interrupted (e.g., by pressing Ctrl+C). It turns off the buzzer, enables the LCD backlight, clears the LCD, and displays a farewell message before exiting.
  buzzer.off()
  lcd.backlight_enabled = True
  lcd.clear()
  lcd.write_string("I'll be back,\r\nsoon..")
  time.sleep(1)
  lcd.clear()
