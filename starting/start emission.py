import base64
import sys
import time
import serial
from toptica.lasersdk.dlcpro.v3_3_3 import DLCpro, NetworkConnection, DeviceNotFoundError, DecopError, UserLevel

def power(state):
    if state == "on":
        val = True
    else:
        val = False
    dlcpro.laser1.enabled.set(val)


def run():
    power("on")
    time.sleep(5)
    dlcpro.laser1.dl.cc.current_set.set(30)
    time.sleep(5)
    dlcpro.laser1.dl.cc.current_set.set(35)
    time.sleep(5)
    dlcpro.laser1.dl.cc.current_set.set(40)
    time.sleep(5)
    power("off")


PORT = "COM20"
BAUD = 57600
N_SAMPLES = 1000
CMD = "Los \n"

dlcpro=DLCpro(NetworkConnection('My Laser'))
dlcpro.open()

run()

power("off")
dlcpro.close()