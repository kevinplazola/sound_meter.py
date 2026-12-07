# sound_meter.py

### Summary:

This project takes input from a sound sensor and, based on how loud its environment is, it relays that information to a separate display screen.

<img width="3024" height="4032" alt="IMG_2702" src="https://github.com/user-attachments/assets/59df5c8a-9a31-4b53-9844-8e06c623b6ea" />

Based on the sensor's input, it sends the data from the sensor to the display and shows if the environment around the sensor is too loud. The sound sensor's sensitivity can be changed by the user to determine how loud the environment has to be for the "alarm" (Buzzer) to trigger. The higher the sensitivity, the less sound has to be made to set off the "alarm".

## What Do I Need?

### Materials:
1. Raspberry Pi
2. T-Clobber
3. Breadboard
4. Phillips-Head Screwdriver (Fine-Tip preferred)
5. 10 Male-to-Female Wires
6. 16x2 I2C LCD Display Screen
7. Elecbee LM393 Sound Sensor
8. Buzzer

### Wiring:
**MAKE SURE THAT THE RASPBERRY PI IS UNPLUGGED WHEN WIRING, OR ELSE YOU RUN THE RISK OF FRYING THE RASPBERRY PI AND SENSORS!!**

<img width="3024" height="4032" alt="IMG_2705" src="https://github.com/user-attachments/assets/22b08d10-25e5-4a92-9edb-9640e7f8d07a" />



- Connect **OUT** (Could also be called DO) to a **GPIO pin (General-Purpose Input/Output, allows objects/hardware to be wired to a pin and be able to communicate with the Raspberry Pi)**
- Connect **GND** to **Ground (GND)**
- Connect **VCC (Voltage at Common Collector, voltage that is given to the module/sensor)** to **3V3 (3 Volts)**

<img width="3024" height="4032" alt="IMG_2706" src="https://github.com/user-attachments/assets/e8b26b07-e786-4fcb-a017-b877f106488d" />

- Connect **GND** to **Ground (GND)**
- Connect **VCC** to **5.0V (5 Volts)**
- Connect **SDA** to **SDA (Serial Data, transfers data from the Raspberry Pi to I2C devices)**
- Connect **SCL** to **SCL (Serial Clock, allows for timing and speed measurements)** (**Make sure** that it is SCL and not SCLK (same purpose as the SCL pin but communicates to SPI (Serial Peripheral Interface) devices like SD cards), as these are different pins)

<img width="3008" height="2256" alt="3841c318-2750-4c5d-a096-2526bb8c505e" src="https://github.com/user-attachments/assets/aee5b013-a0ac-4a97-835a-fd3631e07ade" />

- Connect **GND** to **Ground (GND)**
- Conncet **I/O (Input-Output)** to **GPIO pin**
- Connect **VCC** to **3V3**

## Writing the Code:
Now that we have everything wired, we can now **turn on** the Raspberry Pi and start coding. But before we start coding, we have to make sure that we have a virtual environment set up. You use a virtual environment because certain libraries can conflict with each other, and a virtual environment allows you to avoid this by reverting to a "clean" version of Python.
- If you don't have a virtual environment set up yet, follow these steps:
  - Create a folder where you want all your Python scripts to be located. (You can also use another folder if you'd like)
  - Open your Terminal and type in this command:
    ```
    cd folder_name
    ```
    Make sure that you change folder_name to the actual folder name. You may also already be in another directory (folder). To get back to where you are in no directory, use this command and then run the first one again:
    ```
    cd ..
    ```
    This command allows you to back out of a directory whenever you need to.
  - Once inside the desired directory, install the venv program by typing the following command:
    ```
    sudo apt install python3-venv
    ```
    **Make sure that you are in the directory where you would like to install this.**
  - After running the program, we now need to install the virtual environment. Type and run the following command:
    ```
    python3 -m venv venv --system-site-packages
    ```
  - To activate the virtual environment, you must use the following command:
    ```
    source venv/bin/activate
    ```
    You must type this command in before installing any libraries. Make sure that you remember this as if you want to make anymore projects in the future this will be a huge help. **NOTE: This command will only work when in the correct directory!**
  - Try installing this library:
    ```
    pip install cosway
    ```
    If it runs without fail, then congratulations, you now have a virtual environment installed!
- After installing your virtual environment, on your Raspberry Pi, go to Menu (Top left of the screen, looks like a raspberry) --> Preferences --> Raspberry Pi Configuration --> Interfaces and enable I2C. Should look something like this:

<img width="1640" height="923" alt="image" src="https://github.com/user-attachments/assets/d29773c9-d5ef-418e-83ac-a40fbb18db8b" />

If this setting is not enabled, the project will not work.

- Activate your virtual environment (source venv/bin/activate) and install the following library:
  ```
  pip install RPLCD smbus2
  ```
- After installing the library, make sure your LCD display is wired correctly. After that, run this command in the Terminal:
  ```
  i2cdetect -y 1
  ```
  This ensures that your Pi is reading and receiving a signal from the display. If it is, it should display a number. This number is vital to the code, as you need it to write to the display. Once you have this number, put 0x in front of it (For example, if the number I got was 20, I would then put 0x in front to make it 0x20); that is now your LCD display's address, and this is how we are going to be able to communicate with it. Also, make sure to mark down its position using the columns and rows. Make sure when marking down the rows you start from index zero (start counting up from 0). Look at the photos below if stuck:

<img width="3440" height="1440" alt="20261207_08h53m13s_grim" src="https://github.com/user-attachments/assets/f0ad9763-7392-4ea6-8911-281c972f46f1" />


<img width="3440" height="1440" alt="20261207_08h54m48s_grim" src="https://github.com/user-attachments/assets/9e11b29c-04da-41be-b5df-2a568a0a2462" />


  
- Make sure that you adjust the sensor's sensitivity to sound by using a (Fine-Tip) Phillips-Head Screwdriver (Looks like an X). Locate the blue box on the sensor; it should have a blue-boxed exterior and a grey X inside. This is also called the Potentiometer. Turn the dial until the status LED first turns off when it is quiet. Test it by making sound at the distance that is going to be used, and adjust as needed.
- Once we are done with these steps, we are ready to start coding.
  - Create a program called 'sound_meter.py' (or whatever you decide to name it):
  You can do this in the terminal by using:
  ```
  touch sound_meter.py
  ```
```python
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
    self.running = True
  def normal_slvl(self):
    # This function is called when the sound level is normal. It clears the LCD and displays a message indicating that the environment is quiet. It also sets the is_alert flag to False, indicating that there is no alert currently active.
    if not self.running:
      return
    self.lcd.clear()
    self.lcd.write_string("It's quiet,\r\ntoo quiet...")
    self.is_alerting = False
  def alert_slvl(self):
    # This function is called when the sound level exceeds a certain threshold. It first checks if an alert is already active (is_alerting flag). If not, it sets the is_alerting flag to True, clears the LCD, and displays a message indicating that sound has been detected. It then flashes the LCD backlight and buzzes the buzzer for 3 seconds, followed by a 2-second pause before returning to the normal sound level state.
    if self.is_alerting or not self.running:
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
  sound_level.running = False
  time.sleep(0.6)
  buzzer.off()
  lcd.backlight_enabled = True
  lcd.clear()
  lcd.write_string("I'll be back,\r\nsoon..")
  time.sleep(1)
  lcd.clear()
```
