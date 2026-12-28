#include <cassert>
#include <iostream>
const int A0=14;
static int sample,waitms;
static float output;
int analogRead(int pin){assert(pin==A0);return sample;}
void delay(int d){waitms=d;}
struct SerialMock{
 void begin(int b){assert(b==9600);}
 void println(float v,int places){assert(places==3);output=v;}
}Serial;
#include "ejemplo_adc.ino"
int main(){
 setup();
 for(sample=0;sample<1024;++sample){loop();assert(output==sample*5.0f/1024);assert(waitms==100);}
 std::cout<<"PASSED exact sketch: all 1024 ADC output estimates, ideal Vref=5 V; host mock only\n";
}
