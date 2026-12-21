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

### Resultado parcial y límite del método

El [manuscrito](PROOF.md) prueba que cualquier cobertura tendría un primo de al menos 47 en su mínimo común múltiplo. Además, tres módulos distintos tendrían que compartir su mayor factor primo y cada uno tendría otro factor primo distinto de al menos 23. La sección 7 precisa cuánto deben sumar sus contribuciones. La idea de ordenar las coordenadas procede de [esta nota](https://github.com/1337isnot1337/solved-conjectures/blob/6aacd2bb/research/erdos-273-shifted-prime-cover/ordered-coordinates.md), cuyo umbral para los factores auxiliares es 3. También son relevantes su [comparación convexa](https://github.com/1337isnot1337/solved-conjectures/blob/15382620/research/erdos-273-shifted-prime-cover/convex-domination.md) y el [trabajo de Majchrzak](https://doi.org/10.5281/zenodo.25027823). Se revisaron las [búsquedas de construcciones](https://github.com/the-omega-institute/trureturing/issues/9507) y la [discusión del resultado estructural](https://github.com/1337isnot1337/solved-conjectures/issues/1125). No se identificó una solución completa. La comprobación de antecedentes no garantiza prioridad.

Se asignaron 20 agentes en grupos sucesivos. La revisión adversarial no dejó objeciones abiertas sobre las dos pruebas, su extensión de la sección 7 ni el bloqueo. Se contrastaron la compresión, las normalizaciones, los redondeos y la cola. En el caso B, el incremento de la sección 7 es 0.002769135762 aproximadamente, y la cota resultante es inferior a 0.999865. Las comprobaciones son internas. La decisión editorial sigue pendiente.

El [certificado del bloqueo](barrier/weighted.md) fija una disposición normalizada de las 16 clases. Su contribución inicial supera 0.911 y los términos hasta 89 superan 0.089 para todos los multiplicadores permitidos. El programa visitó 807635 nodos y la repetición con el detector de comportamiento indefinido confirmó el resultado. Esto impide cerrar el problema ajustando solo los parámetros de esta estimación. No se gastó en RunPod en este proyecto.

**Siguiente paso matemático.** En la disposición concreta del certificado, calcular conjuntamente las intersecciones de los módulos fuera del núcleo que ahora se descuentan uno a uno. Para cada par de módulos, agrupar sus fases por el máximo común divisor y comprobar si las dos intersecciones mínimas son compatibles sin un solapamiento adicional. Una mejora debe funcionar uniformemente sobre las demás disposiciones antes de extraer una conclusión general.

### Envío externo

El 21 de diciembre de 2026 se envió el [manuscrito revisado](https://github.com/srfahd/erdos-273/blob/a52377bf319eb79530a94fe5c07888e2a81a8b74/PROOF.md) con código y certificado del bloqueo como resultado parcial, firmado por Fahd Afwallah con declaración de uso de IA y autorización de publicación. Erdős Problem a Day confirmó la recepción con identificador `8SCTEX`. El envío está en cola. [Dirección prevista si se publica](https://erdosproblemaday.com/submission/8sctex). Revisar cualquier objeción de los evaluadores antes de modificar el resultado enviado.

## Segunda ronda · Intersecciones entre clases adicionales

La disposición de la barrera deja 988 puntos libres de 5040 antes de añadir las clases extra. El cálculo exacto de `python3 -B -m experiments.forest` encuentra 114 pares con coste conjunto positivo. En particular, 96 y 108 pierden juntos al menos 1/864 más que las dos cotas individuales.

Para un módulo m, el beneficio de la fase a sobre el complemento del núcleo es el número de puntos libres congruentes con a módulo mcd(m,5040) dividido por mcm(m,5040). Se carga la diferencia con el beneficio óptimo. Para m y n con mcd(m,n) divisor de 5040, se suma además la fracción de intersección libre, contando las posiciones compatibles y dividiendo por mcm(5040,m,n). Se elige un bosque por Kruskal, priorizando el mínimo conjunto por pareja. Cada punto libre tocado por k clases aporta a lo sumo k−1 aristas del bosque si k>0. Por tanto se pueden sumar los costes de las aristas con una sola penalización individual por vértice. Se minimiza sobre las fases por programación dinámica desde las hojas. La idea de usar un bosque para acotar uniones también figura en la [búsqueda de trureturing](https://github.com/the-omega-institute/trureturing/issues/9507).

El descuento adicional certificado para esta disposición concreta es 25305643/5334336000, aproximadamente 0.004744. No se puede transferir directamente a todas las disposiciones. Siguiente paso. Acotar el coste de todas las potencias de los primos grandes mediante convoluciones condicionales sobre los factores pequeños.

### Ronda 2 · Tres primos grandes y cinco factores en total

Con los multiplicadores 2 entre 11 y 503 y 3 en adelante, una convolución de variables independientes condicionada a la parte 7-lisa da 0.995455 como cota para la familia de módulos con a lo sumo dos primos distintos mayores que 7. El cálculo inicial tuvo un error al indexar una tabla auxiliar de supervivientes en 5040. Se retiró esa tabla y se acumularon directamente las 48 contribuciones para la minimización. El revisor reprodujo el cálculo corregido con sanitizadores de enteros. Esta vía no maneja directamente las interacciones entre factores distintos.

Una idea más fuerte consiste en muestrear una pareja uniforme de potencias disponibles y aplicar Jensen antes de tomar la esperanza. Esto maneja también los módulos con tres primos grandes y ningún factor de 3, 5 o 7. En la primera ejecución de `triples/pairs.cpp` la suma de las 48 contribuciones es 0.087022195309708. La cola de `triples/mod105.py` usa criba simultánea módulo 3, 5 y 7. Su suma es inferior a 0.001026. La cota completa preliminar es 0.995980, redondeada al alza. Los dos revisores reprodujeron el cálculo por piezas. Siguiente paso. Cuantificar cuántas excepciones son imprescindibles y comprobar qué ocurre al relajar la restricción de nuevo.
