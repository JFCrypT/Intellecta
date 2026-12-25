// Harness del sketch íntegro, con reloj y puerto serie simulados.
#include <cassert>
#include <cmath>
#include <vector>
unsigned long reloj = 0;
unsigned long micros() { return reloj; }
struct Puerto {
  std::vector<float> out;
  void begin(unsigned long) {}
  void println(float x, int) { out.push_back(x); }
} Serial;
#include "ejemplo_pid_integral.ino"
int main() {
  setup();
  for (unsigned long k=1;k<=4;++k) {
    reloj=k*250000;
    loop(); loop();
  }
  assert(Serial.out.size()==4);
  assert(std::abs(integral-1.5f)<1e-6f);
  assert(std::abs(Serial.out.back()-3.0f)<1e-6f);
  assert(ePrev==2.0f);
  // Medición de dt real, incluida irregularidad.
  reloj=0; integral=0; t=0; ePrev=1; Serial.out.clear(); setup();
  reloj=260000; loop(); reloj=520000; loop();
  assert(std::abs(integral-(t+t*t/2))<1e-6f);
}
