#!/usr/bin/env python3
from time import sleep
import subprocess
from adafruit_servokit import ServoKit

import board
import busio
import adafruit_pca9685
i2c = busio.I2C(board.SCL, board.SDA)
hat = adafruit_pca9685.PCA9685(i2c)
hat.frequency = 60

kit = ServoKit(channels=16) # Global kit for servos


def init_hat():
    """Ensure all servos are closed and leds off"""
    for i in range(0, 8): # set all servos are closed
        kit.servo[i].angle = 90
    for i in range (8, 16): # turn off leds
        hat.channels[i].duty_cycle = 0

def open_drawer(drawer_id):
    """Open selected drawer, then reverse after a short time"""
    real_servo = drawer_id - 1
    kit.servo[real_servo].angle = 0 # decrement id by 1 to get it into 0-15
    if real_servo < 8: # stop from assigning to a servo
        hat.channels[15 - real_servo].duty_cycle = 0xffff # led on

def close_drawer(drawer_id):
    real_servo = drawer_id - 1
    kit.servo[real_servo].angle = 90
    if (real_servo) < 8: # stop from assigning to a servo
        hat.channels[15 - real_servo].duty_cycle = 0 # led off

if __name__ == "__main__":

    init_hat()

    open_drawer(1)
    sleep(5)
    close_drawer(1)