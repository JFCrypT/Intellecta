void setup() { Serial.begin(9600); }
void loop() {
  int k = analogRead(A0);
  float v = k * 5.0 / 1024;
  Serial.println(v, 3);
  delay(100);
}
