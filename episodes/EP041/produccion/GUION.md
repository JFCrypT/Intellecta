# EP041 · Tensores
## 1 — Hook y orden
¿Una matriz puede describir las tensiones en distintas direcciones de un material? Para entenderlo, empecemos por los tensores. Un escalar tiene orden cero; un vector, uno; y una matriz puede representar uno de orden dos.
## 2 — Producto tensorial
Tomemos dos vectores. Su producto tensorial, o diádico, multiplica cada componente de uno por cada componente del otro. El resultado es esta matriz: tres, cuatro, seis y ocho.
## 3 — Rehook: tercer índice
¿Y si agregamos otro vector? Aparece un tercer índice: dos matrices que forman un tensor de orden tres. Al contraer ese índice con el vector, obtenemos nuevamente una matriz.
## 4 — Significado físico
Pero un tensor geométrico no es solo un arreglo. Sus componentes cambian según reglas al cambiar la base. En mecánica, el tensor de tensiones da la tracción sobre una superficie con normal unitaria.
## 5 — Otras aplicaciones
También describe la inercia y aparece en las ecuaciones de fluidos. En inteligencia artificial, se suele llamar tensor a arreglos multidimensionales, por ejemplo una imagen RGB.
## 6 — Python
En Python, NumPy permite calcular el producto tensorial y la contracción con einsum, indicando qué índices se multiplican y cuáles se suman.
## 7 — Octave
En Octave podemos construir las dos capas y contraerlas con una suma ponderada. Mismo resultado en ambos. ¿Dónde usarías tensores?
