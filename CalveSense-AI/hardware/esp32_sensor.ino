/*
 CalveSense ESP32 + MPU6050 sensor logger.
 Emits CSV over Serial. Bench prototype only; no calving prediction.
 Wiring (common ESP32 defaults): MPU6050 SDA -> GPIO21, SCL -> GPIO22,
 VCC -> 3V3 (check breakout specifications), GND -> GND.
 Install Adafruit MPU6050 and Adafruit Unified Sensor libraries.
*/
#include <Wire.h>
#include <Adafruit_MPU6050.h>
#include <Adafruit_Sensor.h>

Adafruit_MPU6050 mpu;
const unsigned long SAMPLE_INTERVAL_MS = 50; // 20 Hz initial bench setting
unsigned long lastSample = 0;

void setup() {
  Serial.begin(115200);
  delay(500);
  Wire.begin(21, 22);
  if (!mpu.begin()) {
    Serial.println("#ERROR,MPU6050_NOT_FOUND");
    while (true) delay(1000);
  }
  mpu.setAccelerometerRange(MPU6050_RANGE_4_G);
  mpu.setGyroRange(MPU6050_RANGE_500_DEG);
  mpu.setFilterBandwidth(MPU6050_BAND_21_HZ);
  Serial.println("timestamp_ms,ax_g,ay_g,az_g,gx_dps,gy_dps,gz_dps");
}
void loop() {
  unsigned long now = millis();
  if (now - lastSample < SAMPLE_INTERVAL_MS) return;
  lastSample = now;
  sensors_event_t accel, gyro, temp;
  mpu.getEvent(&accel, &gyro, &temp);
  float ax_g = accel.acceleration.x / 9.80665;
  float ay_g = accel.acceleration.y / 9.80665;
  float az_g = accel.acceleration.z / 9.80665;
  float gx_dps = gyro.gyro.x * 57.29578;
  float gy_dps = gyro.gyro.y * 57.29578;
  float gz_dps = gyro.gyro.z * 57.29578;
  Serial.printf("%lu,%.5f,%.5f,%.5f,%.5f,%.5f,%.5f\n",
                now, ax_g, ay_g, az_g, gx_dps, gy_dps, gz_dps);
}
