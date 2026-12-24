# Day 1 report: 24 December 2026

## What you did
1. **Received all the Phase 1 parts.**
2. **Connected the ESP32-S3 board to the Mac** through the USB hub. The Mac recognised it, so the cable and hub carry data as well as power.
3. **Got the Mac ready to program the board.** Installed arduino-cli 1.6.1 (builds programs and sends them to the board) and ESP32 support 4.0.0.
4. **Put the board into loading mode by hand** with BOOT and RST. The first attempt to load failed because the factory demo didn't respond.
5. **Replaced the factory demo with your own program.** The big light blinks blue, and the Mac received the board's "light ON" / "light OFF" messages.
6. **Set up the multimeter correctly:** dial on 20 in the V⎓ group, black lead in COM, red lead in VΩmA.
7. **Tried measuring the 3V3 pin.** The reading moved between about 2.8 and 3.2 V.

## What is still open
- **No steady 3.3 V reading yet.** The tips were probably slipping on the small pins. The board runs normally, so we are assuming 3.3 V for now. We can check it properly once it is wired to the breadboard.
- The second ESP32 board, breadboards, screen and sensor have not been tested.

## Words you learned
| Word | Meaning |
|---|---|
| Voltage (V) | The electrical "push" between two points |
| GND (ground) | The zero point that voltage is measured from |
| 3V3 | The pin that supplies about 3.3 volts |
| Short circuit | Electricity taking a direct path with nothing to limit it |
| BOOT / RST | BOOT, held during a restart, readies the board for a new program; RST restarts it |
| `setup()` / `loop()` | Code that runs once at the start / code that repeats forever |

## Homework (about 20 minutes, no wiring)

**1. Read your program.** Open `projects/01-blink/01-blink.ino`. Find the line that turns the light on and the two lines that make it wait.

**2. Change it.** Make the light blink **purple**, on for 1 second and off for 1 second. Save the file; we will load it tomorrow.
Hint: the last three numbers in `rgbLedWrite` are red, green and blue, and `delay` counts in thousandths of a second.

**3. Look at one LED.** Is one leg longer than the other? Guess what that is for.

**4. Think about this.** Tomorrow we put a **resistor**, a part that limits how much electricity flows, in line with the LED. What might happen to the LED without it?

**5. Put these together for tomorrow:** 1 breadboard, 1 red LED, one 220 ohm resistor (330 is also fine), 2 male-female jumper wires, and the ESP32 with its cable.

Guesses are fine for 3 and 4. We will go through the answers tomorrow.

## Tomorrow
1. Load your purple version.
2. Learn how the breadboard's holes are connected.
3. Build your first circuit: an LED and a resistor.
4. Make your program blink that LED.
