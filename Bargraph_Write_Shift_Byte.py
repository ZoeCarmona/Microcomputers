# Archivo: Bargraph_Write_Shift_Byte.py
from machine import Pin
import utime

# Definir los pines para los 8 LEDs (GPIO 2–9)
leds = [Pin(i, Pin.OUT) for i in range(2, 10)]

def Write_Byte(Cte_Byte):
    """Escribe un byte en los LEDs."""
    for i, led in enumerate(leds):
        led.value((Cte_Byte & (1 << (7-i))) > 0)

def On_Off_LEDs(Delay):
    """Enciende y apaga todos los LEDs con un retardo."""
    Write_Byte(0xFF)
    utime.sleep(Delay)
    Write_Byte(0x00)
    utime.sleep(Delay)

def Nibbles(Delay):
    """Alterna entre los 4 LEDs izquierdos y los 4 derechos."""
    Write_Byte(0x0F)  # LEDs derechos
    utime.sleep(Delay)
    Write_Byte(0xF0)  # LEDs izquierdos
    utime.sleep(Delay)

def Half_Nibbles_Right(Delay):
    """Mueve dos LEDs encendidos de izquierda a derecha."""
    sequence = [0x03, 0x0C, 0x30, 0xC0]
    for byte in sequence:
        Write_Byte(byte)
        utime.sleep(Delay)

def Half_Nibbles_Left(Delay):
    """Mueve dos LEDs encendidos de derecha a izquierda."""
    sequence = [0xC0, 0x30, 0x0C, 0x03]
    for byte in sequence:
        Write_Byte(byte)
        utime.sleep(Delay)

def Shift_Right(Delay):
    """Mueve un LED de izquierda a derecha."""
    for i in range(8):
        Write_Byte(0x80 >> i)
        utime.sleep(Delay)

def Shift_Left(Delay):
    """Mueve un LED de derecha a izquierda."""
    for i in range(8):
        Write_Byte(0x01 << i)
        utime.sleep(Delay)

def Zig_Zag(Delay):
    """Mueve un LED en patrón de zigzag."""
    sequence = [0x80, 0x40, 0x20, 0x10, 0x08, 0x04, 0x02, 0x01,
                0x02, 0x04, 0x08, 0x10, 0x20, 0x40]
    for byte in sequence:
        Write_Byte(byte)
        utime.sleep(Delay)
