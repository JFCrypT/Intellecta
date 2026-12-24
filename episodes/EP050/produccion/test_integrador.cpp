#include "Integradores.h"
#include <cassert>
#include <cmath>
int main() {
  Integradores I(0.25f,1.0f);
  for(int k=1;k<=4;++k) I.actualizar(1.0f+k*I.Ts);
  assert(std::abs(I.integralRect-1.375f)<1e-6f);
  assert(std::abs(I.integralTrap-1.5f)<1e-6f);
  assert(std::abs(2*I.integralTrap-3)<1e-6f);
}
