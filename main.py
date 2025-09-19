# Archivo: main.py
from machine import Pin
import utime
from Bargraph_Write_Shift_Byte import *

# Pines de entrada con resistencia pull-up interna
P11 = Pin(11, Pin.IN, Pin.PULL_UP)  # GPIO11 como entrada
P15 = Pin(15, Pin.IN, Pin.PULL_UP)  # GPIO15 como entrada
P17 = Pin(17, Pin.IN, Pin.PULL_UP)  # GPIO17 como entrada

# Retardo base
Delay = 0.125

def Off():
    """Apaga todos los LEDs enviando un byte de ceros."""
    Write_Byte(0x00)

# Bucle principal
while True:
    # Construir el estado en el orden: P11 (MSB), P15, P17 (LSB)
    state = (P11.value() << 2) | (P15.value() << 1) | P17.value()

    # Selección del patrón de LEDs según la tabla oficial
    if state == 0:      # 000
        Off()
    elif state == 1:    # 001
        On_Off_LEDs(Delay)
    elif state == 2:    # 010
        Nibbles(Delay)
    elif state == 3:    # 011
        Half_Nibbles_Right(Delay)
    elif state == 4:    # 100
        Half_Nibbles_Left(Delay)
    elif state == 5:    # 101
        Shift_Right(Delay)
    elif state == 6:    # 110
        Shift_Left(Delay)
    elif state == 7:    # 111
        Zig_Zag(Delay)

    utime.sleep(0.1)
