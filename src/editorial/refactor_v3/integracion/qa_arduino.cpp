#include <cassert>
#include <cmath>
#include <iostream>
#include <vector>
static unsigned long mock_now;
unsigned long micros(){return mock_now;}
struct SerialMock {
    int baud=0; std::vector<float> prints;
    void begin(int b){baud=b;}
    void println(float v,int digits){assert(digits==4); prints.push_back(v);}
} Serial;
#include "ejemplo_pid_integral.ino"
static void reset(){
    integral=0.0f; ePrev=1.0f;t=0.0f;tPrev=0;mock_now=0;Serial.prints.clear();setup();assert(Serial.baud==115200);
}
int main(){
    reset();
    mock_now=249999;loop();assert(Serial.prints.empty());
    for(unsigned long us: {250000UL,500000UL,750000UL,1000000UL}){mock_now=us;loop();}
    assert(Serial.prints.size()==4);
    assert(fabsf(integral-1.5f)<1e-6f);assert(fabsf(Serial.prints[0]-.5625f)<1e-6f);assert(fabsf(Serial.prints.back()-3.0f)<1e-6f);
    mock_now=1250000;loop();assert(Serial.prints.size()==4);
    std::cout<<"regular 4 samples, integral="<<integral<<", output="<<Serial.prints.back()<<"\n";
    reset();
    // Delays over the 250 ms threshold. The actual code does not clamp the last interval to 1 s.
    for(unsigned long us: {270000UL,540000UL,800000UL,1070000UL}){mock_now=us;loop();}
    assert(Serial.prints.size()==4);
    assert(fabsf(t-1.07f)<1e-6f);assert(fabsf(integral-(t+0.5f*t*t))<2e-6f);
    mock_now=1400000;loop();assert(Serial.prints.size()==4);
    std::cout<<"irregular 4 samples, t="<<t<<", integral="<<integral<<", output="<<Serial.prints.back()<<"\n";
    std::cout<<"PASS host harness only; not compiled for actual Arduino board, not a hardware test\n";
}
