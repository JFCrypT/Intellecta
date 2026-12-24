// Ejemplo independiente: error angular lineal simulado; no mueve actuadores.
#include "Integradores.h"
const unsigned long periodoUs = 250000UL;
const float Ki = 2.0f; // V/(rad*s)
Integradores I(0.25f, 1.0f);
unsigned long anterior;
unsigned int k = 0;

void setup() {
  Serial.begin(115200);
  anterior = micros();
}
void loop() {
  unsigned long ahora = micros();
  if (k < 4 && ahora - anterior >= periodoUs) {
    anterior += periodoUs;
    ++k;
    float error = 1.0f + k * I.Ts;
    I.actualizar(error);
    Serial.print(I.integralRect, 4);
    Serial.print(',');
    Serial.print(I.integralTrap, 4);
    Serial.print(',');
    Serial.println(Ki * I.integralTrap, 4);
  }
}
