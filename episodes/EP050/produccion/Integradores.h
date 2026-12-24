#pragma once
struct Integradores {
  float Ts;
  float errorAnterior;
  float integralRect = 0;
  float integralTrap = 0;
  Integradores(float periodo, float errorInicial) : Ts(periodo), errorAnterior(errorInicial) {}
  void actualizar(float error) {
    integralRect += Ts * errorAnterior;
    integralTrap += (Ts * 0.5f) * (error + errorAnterior);
    errorAnterior = error;
  }
};
