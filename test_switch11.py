from machine import Pin
import utime

P11 = Pin(11, Pin.IN, Pin.PULL_UP)
P15 = Pin(15, Pin.IN, Pin.PULL_UP)
P17 = Pin(17, Pin.IN, Pin.PULL_UP) 

while True:
    print("P11:", P11.value(), "P15:", P15.value(), "P17:", P17.value())
    utime.sleep(0.5)
