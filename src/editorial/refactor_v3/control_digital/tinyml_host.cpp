#include <cstdint>
#include <cassert>
#include <iostream>
char clasificar(int8_t x, int8_t y) {
 int32_t a = int32_t(127)*x - int32_t(127)*y;
 return a>=0 ? 'X':'Y';
}
int main(){
 int n=0;
 for(int i=-127;i<=127;i++) for(int j=-127;j<=127;j++){
  assert(clasificar(i,j)==(i>=j?'X':'Y'));n++;
 }
 assert(clasificar(81,24)=='X');assert(clasificar(24,81)=='Y');assert(clasificar(50,50)=='X');
 std::cout<<n<<" host cases PASS\n";
}
