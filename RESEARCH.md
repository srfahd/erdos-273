# Cuaderno de investigación · Erdős 273

## 21 de diciembre de 2026 · Problema abierto

¿Existe un sistema finito de congruencias que cubra todos los enteros, con módulos **distintos**, todos de la forma \(p-1\) para primos \(p\ge5\)? Un entero puede caer en varias clases.

* [Enunciado de Bloom](https://www.erdosproblems.com/273), [foro](https://www.erdosproblems.com/forum/thread/273), [catálogo de Tao](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml), [Erdős Problem a Day](https://erdosproblemaday.com/problem/273).
* Entre las entradas marcadas como decidibles, [506](https://github.com/rafalwronapl/erdos506-review-package-2026-08-16) y [848](https://github.com/Paulee314/erdos848) tienen soluciones anunciadas con formalizaciones. En 273 un único certificado finito bastaría para probar la existencia. Se desconoce una cota que permita decidir la inexistencia por agotamiento.
* Los barridos en función del [mínimo común múltiplo](https://github.com/soto-kai/erdos273-lcm-bound) dejan infinitas posibilidades. [Eriksson](https://github.com/lluiseriksson/erdos-273-frontier) ensaya una obstrucción por distorsión. [Wang](https://github.com/haosenwang1018/erdos-273-shifted-prime-covering/tree/4f00780b9d5ee207602babbca60934fb30788cb3) publica dos certificados para variantes.

### Reducción por paridad

Sea \(K=\{k\ge 2:2k+1\text{ es primo}\}\). Una clase \(a\bmod 2k\) solo cubre la paridad \(b=a\bmod 2\). En la variable \(x=(n-b)/2\) induce \((a-b)/2\bmod k\). Recíprocamente, levantamos \(r\bmod k\) a \(2r+b\bmod 2k\). Se necesitan y bastan dos coberturas de los enteros con módulos de K, sin ningún módulo repetido entre ambas ni dentro de cada una.

### Primer obstáculo y siguiente paso

Las listas de Wang comparten 29 módulos. Reservar 2, 3 y 6 para una paridad, como sugiere el resumen, aún deja por cubrir una clase módulo 6 en esa paridad. Su ejemplo emplea 27 módulos adicionales que deberían quedar disponibles. Verificar los dos certificados por subdivisión exacta y buscar una forma de acotar simultáneamente las dos paridades.

### Verificación de las familias de Wang

`python3 verify.py --wang` descarga las dos listas del commit citado, comprueba los SHA-256 y verifica primalidad por división entera. Para decidir cobertura, elige el menor primo q del menor módulo activo y separa los enteros como x = j + q y. Si q divide el módulo m, solo queda una rama con módulo m/q. Si q no divide m, se invierte q módulo m en cada rama. Una clase de módulo 1 cierra la rama y una rama sin clases da un hueco. En cada paso disminuye la suma de módulos en cada rama. El argumento es exacto para todos los enteros, incluidos los negativos.

| Clases | Periodo | Nodos verificados |
|---:|---:|---:|
| 30 | 166320 | 42 |
| 1349 | 926269344000 | 260692 |

El resultado confirma el solapamiento de 29 módulos. El modo `python3 verify.py archivo` valida directamente el problema original, con filas de dos enteros (residuo canónico y módulo).

Siguiente paso. Medir hasta dónde llega el método de distorsión con las restricciones de primalidad y contrastarlo con construcciones que dejan huecos reparables.

### Solapamiento exacto y cribado

`python3 excess.py` minimiza una cota inferior del solapamiento forzoso de 22 clases. Para el núcleo de diez módulos divide el periodo 720 en clases y prueba un representante por traslación. A los doce restantes les cobra su intersección mínima con el núcleo por el teorema chino del resto. El resultado es 711641/7776000. Cualquier familia que omita alguna clase del cálculo puede completarse antes de acotar la unión.

El cálculo de distorsión en desarrollo toma como entrada este descuento. Con la cota escalar sola, los primeros primos agotan el margen. La idea es mantener uniforme la distribución inicial y distorsionar solo a partir de 7. Siguiente paso. Certificar hasta dónde alcanza esta mejora y estudiar las familias en que cada módulo contiene como máximo un primo que supera un umbral fijo.

### Núcleo ampliado y control de los supervivientes

Se amplía el núcleo a 16 módulos de periodo 5040. La relajación de sus intersecciones con los restantes módulos admisibles 7-lisos hasta 10000 da una pérdida mínima de 2481631331/16003008000. Una segunda implementación en C++ con normalización afín reprodujo la cifra. El resultado mide una cota inferior, sin presuponer que se alcancen simultáneamente todos los mínimos.

Para mejorar el tratamiento de los factores grandes, se comprimen también los puntos que sobreviven al núcleo. Esto descuenta parte de la pérdida en cada etapa posterior. El siguiente paso es comprobar por separado el caso sin primos mayores de 43 y el caso en que cada módulo contiene como máximo un primo mayor de 19.

### Certificados candidatos

`python3 -B bounds.py smooth` arroja 0.999932290929 para módulos 43-lisos. `python3 -B bounds.py mixed` arroja 0.997094919885 para módulos con a lo sumo un primo distinto mayor que 19. Los dos valores son redondeos informativos y la decisión usa fracciones exactas. Siguiente paso. Revisar la demostración completa, volver a ejecutar ambos certificados y documentar el límite de la estimación al admitir todos los factores.
