# Project 01 – LED Control

## Overview
This project controls an **8-LED bargraph** using a **Raspberry Pi Pico W** programmed in **MicroPython**.  
Three switches connected to GPIO pins act as inputs to select different LED patterns.

---

## Files
- **`main.py`** → Main program. Reads switch states (GP11, GP15, GP17) and selects the LED pattern.  
- **`Bargraph_Write_Shift_Byte.py`** → Helper functions to drive the LED bargraph (shift left, right, zig-zag, blink, etc.).  
- **`test_switch11.py`** → Debug script used to verify correct wiring of switches and Pico pins (not part of final functionality).  

---

## Hardware
- Raspberry Pi Pico W  
- 8-LED bargraph  
- 220 Ω resistors (one per LED)  
- 3 DIP switches (or pushbuttons)  
- Breadboard + wires  

**Connections**  
- LEDs → GPIO2–GPIO9  
- Switches:  
  - GP11, GP15, GP17 → one side of switches  
  - Other side of switches → GND  

---

## Usage
1. Install **MicroPython** on your Pico W.  
2. Open **Thonny IDE**.  
3. Copy `main.py` and `Bargraph_Write_Shift_Byte.py` to the Pico.  
4. Reset the board.  
5. Use the 3 switches to select a pattern:

-------------------------------------------------------------
| GP11 | GP15 | GP17 | Pattern                              |
|------|------|------|--------------------------------------|
|  0   |  0   |  0   | Off (all LEDs)                       |
|  0   |  0   |  1   | Blink (all on/off)                   |
|  0   |  1   |  0   | Nibbles (half bar alternates)        |
|  0   |  1   |  1   | Half_Nibbles_Right (pairs moving →)  |
|  1   |  0   |  0   | Half_Nibbles_Left (pairs moving ←)   |
|  1   |  0   |  1   | Shift_Right (single LED →)           |
|  1   |  1   |  0   | Shift_Left (single LED ←)            |
|  1   |  1   |  1   | Zig_Zag (bounce left/right)          |
-------------------------------------------------------------

---
