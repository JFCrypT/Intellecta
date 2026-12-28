// Arduino UNO R3. Potenciómetro 0…5 V nominal en A0.
// Sensor digital limpio, niveles compatibles UNO R3, en D2.
// LED integrado D13. Sin ensayo en placa física.
volatile uint32_t pulsos = 0;
void cuenta() { pulsos++; }

void setup() {
  pinMode(2, INPUT_PULLUP);
  pinMode(13, OUTPUT);
  Serial.begin(9600);
  attachInterrupt(digitalPinToInterrupt(2), cuenta, FALLING);
}

void loop() {
  int k = analogRead(A0);
  digitalWrite(13, k >= 512);
  noInterrupts();
  uint32_t n = pulsos;
  interrupts();
  Serial.println(n);
  delay(100);
}
