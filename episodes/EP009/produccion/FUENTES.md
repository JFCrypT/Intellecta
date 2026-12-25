- Arduino documentación oficial PWM y analogWrite: https://docs.arduino.cc/learn/microcontrollers/analog-output/ (página identificada, extracción web sin texto; verificar detalles de placa antes de afirmar frecuencia concreta).
- Arduino API reference: https://docs.arduino.cc/language-reference/en/functions/analog-io/analogWrite/
- Modelo propio con pulsos ideales 0–5 V, 1 kHz; valores didácticos, no frecuencia de una placa específica. Para RC ideal se resuelve la EDO de primer orden en cada intervalo y se impone periodicidad.

- Arduino, documentación oficial Secrets of Arduino PWM: https://docs.arduino.cc/tutorials/generic/secrets-of-arduino-pwm/ ; operación con temporizadores, variación de ancho y advertencia de diferencias entre modos/placas. En el ejemplo de analogWrite se especifica resolución de 8 bits y duty aproximado, no frecuencia de un modelo concreto.

- [Arduino, Secrets of PWM](https://docs.arduino.cc/tutorials/generic/secrets-of-arduino-pwm/) y [PWM output](https://support.arduino.cc/hc/en-us/articles/9350537961500-Use-PWM-output-with-Arduino): ancho del pulso, niveles, temporizador, resolución y dependencias de placa.
