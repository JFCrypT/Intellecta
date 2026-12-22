// Ejemplo didáctico EP030. Pico de respuesta simulada, no adquisición física.
// Ku se obtuvo previamente con Ki = Kd = 0.
void setup() {
  Serial.begin(115200);
  const float Ts = 0.005f;
  const int n1 = 599, n5 = 2114;
  const float Ku = 10.0f;
  float Tu = (n5 - n1) * Ts / 4.0f;
  float Kp = 0.6f * Ku;
  float Ti = Tu / 2.0f;
  float Td = Tu / 8.0f;
  float Ki = Kp / Ti;
  float Kd = Kp * Td;
  Serial.print("Tu [s]: "); Serial.println(Tu, 6);
  Serial.print("Kp: "); Serial.println(Kp, 6);
  Serial.print("Ki [1/s]: "); Serial.println(Ki, 6);
  Serial.print("Kd [s]: "); Serial.println(Kd, 6);
}
void loop() {}
