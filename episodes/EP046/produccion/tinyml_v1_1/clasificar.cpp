#include <cstdint>
// Núcleo de inferencia para las 2 características ya cuantizadas.
// Caso didáctico: pesos [127,-127], sesgo cero y escalas positivas.
char clasificar(int8_t x, int8_t y) {
    const int32_t acc = 127 * int32_t(x) - 127 * int32_t(y);
    return acc >= 0 ? 'X' : 'Y';
}
#ifdef HOST_TEST
#include <cassert>
int main() {
    assert(clasificar(81,24) == 'X');
    assert(clasificar(24,81) == 'Y');
    for(int x=-127;x<=127;++x)
        for(int y=-127;y<=127;++y)
            assert(clasificar(int8_t(x),int8_t(y))==(x>=y?'X':'Y'));
}
#endif
