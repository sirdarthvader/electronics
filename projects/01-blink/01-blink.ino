// 01 - Blink: turn the board's big colour light blue for half a second,
// then off for half a second, forever.

// The chip's pins are numbered. The colour light is wired to pin 48
// on most boards like this one (a few use 38).
const int LIGHT_PIN = 48;

// Brightness of each colour goes from 0 (off) to 255 (very bright).
const int BRIGHTNESS = 40;

// setup() runs once, when the board starts.
void setup() {
  Serial.begin(115200);  // lets the board send text to the Mac
}

// loop() runs over and over, for as long as the board has power.
void loop() {
  rgbLedWrite(LIGHT_PIN, 0, 0, BRIGHTNESS);  // red, green, blue
  Serial.println("light ON");
  delay(500);  // wait 500 milliseconds = half a second

  rgbLedWrite(LIGHT_PIN, 0, 0, 0);  // all colours off
  Serial.println("light OFF");
  delay(500);
}
