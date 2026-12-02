# Hardware prototype concept

## Version 0.1 — bench prototype
- ESP32 development board
- MPU6050 breakout board (I2C)
- USB power for initial bench testing
- Jumper wires and stable test fixture
- Arduino IDE with Adafruit MPU6050 and Adafruit Unified Sensor libraries

## Common ESP32 I2C wiring
| MPU6050 | ESP32 |
|---|---|
| VCC | 3V3 (check breakout specifications) |
| GND | GND |
| SDA | GPIO 21 |
| SCL | GPIO 22 |

## Later wearable revision
Low-power controller if justified by measured power budget; protected rechargeable battery and charging circuit; GSM module selected after checking network coverage and peak current; rounded sealed lightweight enclosure; animal-safe mount reviewed by a veterinarian.

## Engineering cautions
SIM800L-class modules can have high transmit-current peaks; do not power them from an ESP32 3.3V pin. Confirm logic levels, I2C voltage and breakout specifications. Avoid sharp edges, loose wires, exposed contacts and pinch points. Do not attach an untested breadboard prototype to an animal. Veterinary review and supervised trials are required.
