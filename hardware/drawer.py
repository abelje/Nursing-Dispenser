#!/usr/bin/env python3
from time import sleep
import subprocess
from adafruit_servokit import ServoKit

kit = ServoKit(channels=16) # Global kit for servos

def init_hat():
    """Ensure all servos are closed"""
    for i in range(0, 15): # set all servos are closed
        kit.servo[i].angle = 90

def open_drawer(drawer_id):
    """Open selected drawer, then reverse after a short time"""
    kit.servo[drawer_id-1].angle = 0 # decrement id by 1 to get it into 0-15
    sleep(1.5)
    kit.servo[drawer_id-1].angle = 90

if __name__ == "__main__":

    init_hat()

    open_drawer(0)