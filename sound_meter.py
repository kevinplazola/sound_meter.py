from RPLCD.i2c import CharLCD
from gpiozero import DigitalInputDevice
from gpiozero import PWMOutputDevice
import time
lcd = CharLCD(i2c_expander='PCF8574', address=0x27, port=1, cols=16, rows=2)

sound_sensor = DigitalInputDevice(18, pull_up=True)

buzzer = PWMOutputDevice(19, active_high=False, frequency=1)

buzzer.value = 0.5
time.sleep(0.5)
buzzer.off()

class SoundLevel:
    def __init__(self, lcd, buzzer):
        self.lcd = lcd
        self.buzzer = buzzer
        self.is_alerting = False
        self.running = True
    def normal_slvl(self):
        if not self.running:
            return
        self.lcd.clear()
        self.lcd.write_string("It's quiet,\r\ntoo quiet...")
        self.is_alerting = False

    def alert_slvl(self):
        if self.is_alerting or not self.running:
            return

        self.is_alerting = True
        self.lcd.clear()
        self.lcd.write_string("Sound detected!")
        print("Sound detected!")

        #flashes and buzzes for 3 seconds
        for _ in range(3):
            if not self.running:
                return
            self.lcd.backlight_enabled = False
            self.buzzer.value = 0.5
            time.sleep(0.5)
            if not self.running:
                return
            self.lcd.backlight_enabled = True
            self.buzzer.off()
            time.sleep(0.5)

        time.sleep(2)
        self.normal_slvl()
try:
    sound_level = SoundLevel(lcd, buzzer)
    sound_level.normal_slvl()

    sound_sensor.when_activated = sound_level.alert_slvl

    while True:
        time.sleep(0.1)

except KeyboardInterrupt:
    sound_level.running = False
    time.sleep(0.6)
    buzzer.off()
    lcd.backlight_enabled = True
    lcd.clear()
    lcd.write_string("I'll be back,\r\nsoon...")
    time.sleep(1)
    lcd.clear()
