# sound_meter.py

### Summary:

This project takes input from a sound sensor and, based on how sensitive the sensor is, displays how loud the environment around it is.

<img width="3024" height="4032" alt="IMG_2702" src="https://github.com/user-attachments/assets/59df5c8a-9a31-4b53-9844-8e06c623b6ea" />

Based on the sound sensor's sensitivity, it sends the data from the sensor to the display and shows if the environment around the sensor is too loud. The sound sensor's sensitivity can be changed by the user to determine how loud the environment has to be for the "alarm" (Buzzer) to trigger. The higher the sensitivity, the less sound has to be made to set off the "alarm".

## What Do I Need?

### Materials:
1. Raspberry Pi
2. T-Clobber
3. Breadboard
4. 10 Male-to-Female Wires
5. 16x2 I2C LCD Display Screen
6. Elecbee LM393 Sound Sensor
7. Buzzer

### Wiring:
**MAKE SURE THAT THE RASPBERRY PI IS UNPLUGGED WHEN WIRING, OR ELSE YOU RUN THE RISK OF FRYING THE RASPBERRY PI AND SENSORS!!**

<img width="3024" height="4032" alt="IMG_2705" src="https://github.com/user-attachments/assets/22b08d10-25e5-4a92-9edb-9640e7f8d07a" />



- Connect **OUT** (Could also be called DO) to a **GPIO pin**
- Connect **GND** to **Ground (GND)**
- Connect **VCC** to **3V3**

<img width="3024" height="4032" alt="IMG_2706" src="https://github.com/user-attachments/assets/e8b26b07-e786-4fcb-a017-b877f106488d" />

- Connect **GND** to **Ground (GND)**
- Connect **VCC** to **5.0V**
- Connect **SDA** to **SDA**
- Connect **SCL** to **SCL** (**Make sure** that it is SCL and not SCLK, as these are different pins)

<img width="3008" height="2256" alt="3841c318-2750-4c5d-a096-2526bb8c505e" src="https://github.com/user-attachments/assets/aee5b013-a0ac-4a97-835a-fd3631e07ade" />

- Connect **GND** to **Ground (GND)**
- Conncet **I/O** to **GPIO pin**
- Connect **VCC** to **3V3**

## Writing the Code:
Now that we have everything wired, we can now **turn on** the Raspberry Pi and start coding. But before we start coding we have to make sure that we have a virtual environment set up.
- If you don't have a virtual environment set up yet, follow these steps:
  - Create a folder where you want all your Python scripts to be located. (You can also use another folder if you'd like)
  - Open your terminal and type in this command:
    ```
    cd folder_name
    ```
    Make sure that you change folder_name to the actual folder name
  -
