# DISEÑO PARAMÉTRICO CON FREECAD

## Escena 1 · De una idea a una pieza
En CAD paramétrico, las dimensiones editables gobiernan la geometría. La IA puede proponer código. Vos definís las restricciones y verificás la pieza.

## Escena 2 · Definí los parámetros
Creamos un bloque de cuarenta por treinta por diez milímetros. El orificio central pasante tiene ocho milímetros de diámetro.

## Escena 3 · Código paramétrico en Python
En Python, importamos FreeCAD y el módulo Part. Definimos las cuatro medidas. Generamos el bloque y un cilindro centrado, de radio igual a la mitad del diámetro.

## Escena 4 · Restá el cilindro al bloque
La diferencia booleana resta el cilindro al bloque. El volumen se calcula restando el volumen cilíndrico al del prisma. El resultado es cercano a once mil cuatrocientos noventa y siete milímetros cúbicos.

## Escena 5 · Verificá antes de exportar
Validamos el sólido y su volumen previsto. El ejemplo se comprobó en FreeCAD. Lo mostramos y exportamos a STL. Es una malla triangular sin unidades explícitas.

## Escena 6 · Cambiá una medida y regenerá
Cambiá el diámetro a diez milímetros y ejecutá nuevamente el código. El nuevo volumen es cercano a once mil doscientos quince milímetros cúbicos. Es un script parametrizado, no un árbol persistente de diseño. Volvé a validar y exportar.
