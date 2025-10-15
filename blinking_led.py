# code for blinking led integrated with raspberry pi and pc

import RPi.GPIO as GP
import time
GP.setmode(GP.BOARD)
GP.setup(7, GP.OUT)
GP.setup(11, GP.OUT)
GP.setup(13, GP.OUT)
GP.setup(15, GP.OUT)

while(1):
    GP.output(7, GP.HIGH)
    time.sleep(0.2)
    GP.output(11, GP.LOW)
    time.sleep(0.2)
    GP.output(13, GP.HIGH)
    time.sleep(0.2)
    GP.output(15, GP.HIGH)
    time.sleep(0.2)
    print("LED IS ON!!")
    GP.cleanup()


    