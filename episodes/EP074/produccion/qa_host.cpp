#include <cstdint>
#include <cassert>
#include <cmath>
#include <iostream>
const int INPUT_PULLUP=1, OUTPUT=2, FALLING=3, A0=14;
static int code_adc=0, led=0, pinmode2=-1,pinmode13=-1;
static uint32_t serial_output=0;
static bool irq=true;
static void (*handler)() = nullptr;
static int delay_ms=0;
void pinMode(int p,int m){if(p==2)pinmode2=m; if(p==13)pinmode13=m;}
int analogRead(int p){assert(p==A0);return code_adc;}
void digitalWrite(int p,int v){assert(p==13);led=v;}
void noInterrupts(){irq=false;}
void interrupts(){irq=true;}
void delay(int d){delay_ms=d;}
int digitalPinToInterrupt(int p){return p==2?0:-1;}
void attachInterrupt(int a,void(*f)(),int b){assert(a==0&&b==FALLING);handler=f;}
struct SerialMock{void begin(int b){assert(b==9600);}void println(uint32_t n){assert(irq);serial_output=n;}}Serial;
#include "ejemplo_adc_gpio_isr.ino"
int main(){
 setup();
 assert(pinmode2==INPUT_PULLUP&&pinmode13==OUTPUT&&handler);
 for(int k=0;k<1024;k++){code_adc=k;handler();loop();assert(led==(k>=512));assert(serial_output==(uint32_t)(k+1));assert(irq&&delay_ms==100);}
 pulsos=UINT32_MAX;handler();loop();assert(serial_output==0);
 std::cout<<"1024 valores ADC + contador ISR y copia lógica: PASS host mock (NO hardware)\n";
}
