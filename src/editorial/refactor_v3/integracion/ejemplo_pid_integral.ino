// Señal de prueba, sin actuadores.
const float Ki = 2.0f;
const unsigned long Ts_us = 250000UL;
float integral = 0.0f;
float ePrev = 1.0f, t = 0.0f;
unsigned long tPrev;

void setup() {
    Serial.begin(115200);
    tPrev = micros();
}

void loop() {
    unsigned long now = micros();
    unsigned long du = now - tPrev;
    if (du < Ts_us || t >= 1) return;
    float dt = du * 1e-6f;
    tPrev = now; t += dt;
    float e = 1.0f + t;
    integral += 0.5f*dt*(e+ePrev);
    ePrev = e;
    Serial.println(Ki*integral, 4);
}
