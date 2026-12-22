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

### Certificado conjunto de recuento y concentración

El [manuscrito revisado](https://github.com/srfahd/erdos-273/blob/b8556f3a2a6970b995f8de31a020b07e56bd0cb6/TRIPLES.md) demuestra que cualquier cobertura tendría al menos 67 módulos con cinco o más primos distintos, tres o más de ellos mayores que 7. Algunos de estos módulos compartirían su mayor factor primo q y la suma de q elevado a uno menos su valoración sobre tales módulos excedería tanto 1 como q/40. Son condiciones necesarias. Sigue abierta la existencia.

La primera cuenta directa por densidades de las excepciones exigía 22. Para subir a 67 se cobra cada clase únicamente sobre la mayor fracción que podría quedar fuera del núcleo en su proyección. La penalización por las primeras 66 usa el umbral 1/25000. La cota 0.999999381469277 incluye un descuento deliberadamente limitado en 0.154662. La cota de concentración es 0.998818164488992. El cálculo con 73 excepciones ya no da contradicción por este método. No hay conclusión de existencia para ninguna de estas cantidades.

* `python3 -B -m triples.check` recompila y verifica las dos desigualdades estrictas con enteros y fracciones.
* `python3 -B -m triples.replay` vuelve a compilar las tablas y comprueba los descuentos con máscaras a periodo fijo, otra criba y ordenación directa. Visitó 46285 y 32487 nodos respectivamente.
* La revisión adversarial interna cubrió las dos formas de Jensen, el producto sobre las potencias de un mismo primo, la cola infinita, las correcciones y la poda con penalización monótona. Los revisores reprodujeron las tablas y contrastaron los redondeos. Se precisaron la restricción a potencias de dos y la conservación de candidatos sin cribar. No quedaron objeciones abiertas. La revisión externa sigue pendiente.
* Se volvieron a revisar el catálogo, las búsquedas de GitHub, los [intentos de construcción](https://github.com/reescalder/erdos-273), las [exclusiones finitas](https://github.com/jaredwilder/erdos273-covering-systems), la [cota en Lean](https://github.com/MohamedZohdy9/erdos273-lean) y [Eriksson](https://github.com/lluiseriksson/erdos-273-frontier). No se localizó un cierre convincente. La búsqueda no certifica prioridad.

### Bloqueo del caso sin restricciones

La reducción a parejas deja de ser exacta al aparecer productos de tres o más primos grandes anteriores. Se ensayó otra ruta que retiene las seis clases módulo 6 y reparte cada pérdida entre los módulos disponibles antes de maximizar sus direcciones. En la [disposición adversa](experiments/grid/README.md) la masa disponible tras las clases pequeñas es 0.09413741286. Dos muestras para la estrategia recortada dan 0.09496523 y 0.09484304 antes de la cola. Ampliar el rango de direcciones y cambiar los multiplicadores deja márgenes estimados entre 0.00138 y 0.00150 hasta 4300. La réplica local de la primera muestra ampliada hasta el primo 997 dio 0.09226470. No se han certificado la integración por muestreo, la aproximación de primalidad ni el máximo sobre todas las fases.

En el [experimento de cola](experiments/tail/tail.md) el cálculo para multiplicadores 20/13 desde 11 sin supervivientes da 0.0339093027 para los primos superiores a 4300. Una criba hasta 10000 que toma la peor fase por estado tiene coste estimado por abajo de 0.0010520395 incluso antes de completar la suma infinita. Los dos perfiles de multiplicadores difieren. Estos ensayos están fuera del teorema y no constituyen una imposibilidad general. No se usó RunPod en esta ronda.

**Siguiente paso concreto.** Para q entre 11 y 43 fijar los pagos de la rejilla módulo 6 en la disposición adversa y sustituir la estimación de Sobol por una suma con redondeos dirigidos. Comparar su coste con el intervalo estimado. Para el resto hay que conservar las fases reales de los productos en la criba o justificar un descuento adicional y cubrir todas las disposiciones del núcleo.

### Segundo envío externo

El formulario de Erdős Problem a Day confirmó la recepción de la ampliación para el problema 273 con la referencia `UTZXCH`, en cola para evaluación. Se enlazaron [el manuscrito](https://github.com/srfahd/erdos-273/blob/b8556f3a2a6970b995f8de31a020b07e56bd0cb6/TRIPLES.md), la prueba previa y el repositorio en la misma revisión. Se identificó el antecedente `8SCTEX`, la categoría de resultado parcial, la firma de Fahd Afwallah y la contribución de Codex y sus subagentes. Se autorizó la publicación. [Página prevista si se publica](https://erdosproblemaday.com/submission/utzxch). Este acuse no equivale a un veredicto.

## 22 de diciembre de 2026 · Reducción por grados

Sincronización desde `feat/acoplamiento` y rama nueva `feat/reduccion-global`. El [catálogo](https://erdosproblemaday.com/problem/273) mantiene el problema abierto. La nueva consulta en GitHub no reveló una solución completa. Se volvieron a comprobar los repositorios de [Eriksson](https://github.com/lluiseriksson/erdos-273-frontier), [Veljjanoski](https://github.com/veljjanoski/erdos273), [Jouni](https://github.com/jounih/erdos-273-p59999) y las construcciones retiradas de [Calder](https://github.com/reescalder/erdos-273). El objetivo continúa siendo el caso sin restricciones.

El factor más grande del módulo identifica una etapa q. Hasta cuatro millones no aparece ningún módulo admisible con cinco factores primos distintos mayores que 7. Así, después de separar q y la parte 7-lisa, el coste es un polinomio de grado máximo tres en los indicadores de potencias disponibles. Se puede muestrear simbólicamente una terna uniforme, usar Jensen y sumar sobre las ternas mediante las leyes conjuntas del número de potencias presentes. La primera implementación perdió divisores al ampliar las dimensiones de 2, 3, 5 y 7. Se corrigió reconstruyendo los índices tras generar la rejilla completa. La comparación con el cálculo por muestreo volvió a ser consistente. La hipótesis se comprueba por criba y admite verificación exacta local.

El primer cálculo da 0.0922205841 antes de descontar supervivientes para los primos desde 11. El resto del trabajo es auditar esta transformación, acotar el número de excepciones por encima del corte y averiguar qué parte de la reducción se puede extender al caso sin límite. El ensayo con 350 excepciones y un coste uniforme por excepción produjo 1.00003498 y no basta.

### Dos resultados parciales verificados

* [Al menos 651 módulos mayores que cuatro millones](DEGREE.md). Los multiplicadores ajustados y la criba de excepciones dejan 50.734 candidatos que pueden superar 1/500.000. El coste adicional agrupa por el m.c.d. con 5040 y descuenta el exceso sobre 1/400.000. Se obtiene una cota superior exacta de 0,99999897253881305 si hay a lo sumo 650 excepciones. El descuento se reprodujo a periodo fijo en 64.311 nodos. Una criba independiente encontró 1.211 módulos admisibles con cuatro primos distintos mayores que 7 hasta el corte, ninguno con cinco y un máximo de 402/607 en la comprobación para q mayor que 601. [Cálculo](checks/degree.txt) y [réplica](checks/degree-replay.txt).
* [Exclusión de las coberturas 53-lisas](SMOOTH.md). Separar el primer dígito de cada primo permite dos distorsiones condicionales distintas. Se añadió un bosque de intersecciones entre 22 módulos en cada hoja necesaria. El resultado previo exigía un primo al menos 47. Ahora tiene que existir un primo q de al menos 59 que sea el mayor factor de al menos q módulos distintos con igual exponente en q. El corolario adapta el [argumento clásico del punto privado](https://mathoverflow.net/questions/253250/covering-systems). Se contrastaron las doce etapas con divisores directos a escala reducida, se probaron los enteros con detección de desbordamientos y se repitió la búsqueda a periodo 5040. [Cálculo](checks/split.txt) y [réplica](checks/split-replay.txt).
* La idea de recortar en 1 el coste tras comprimir falla ya para 18 módulos en q = 11. El contraejemplo local está al final de la segunda nota. El fallo afecta a la desigualdad propuesta.
* Las revisiones adversariales internas de las dos pruebas y del criterio siguiente concluyeron sin objeciones matemáticas pendientes. Los cálculos de réplica comparten tablas con los principales. La revisión humana externa está pendiente.

### El intento de cierre general

El [criterio finito suficiente](reduction/README.md) conserva seis filas y permite pagos separados por fila y estado antes de maximizar la contribución de cada módulo sobre sus direcciones. Se obtiene un programa lineal racional para cada primo y cada disposición fija, con 17.980 etapas desde 11 hasta 200.000. Las [colas de estados y potencias](checks/truncate.txt) cuestan menos de 0,000026. Para q superior a 200.000, la [criba módulo 15015](reduction/tail/finite.md) con momentos redondeados hacia arriba da menos de 0,000714. Usar esta última estimación a partir de 4300 cuesta alrededor de 0,0262 y excede el margen observado en los ensayos.

En la [disposición adversa](reduction/rows/README.md), tras las clases 7-lisas quedan más de 0,090806255. La [comprobación directa](checks/rows-small.txt) reprodujo la estimación del bosque de 43 aristas y las 135 filas de la tabla de supervivencia. Los [21 primos hasta 97](checks/rows.txt) cuestan menos de 0,078231, con todas las potencias y sin extrapolar las muestras anteriores. La revisión reprodujo las tablas, las sumas y los límites infinitos. Para esta disposición bastaría acotar el tramo de 101 a 200.000 por debajo de 0,011835. Se necesitan también las demás disposiciones. El criterio es suficiente y podría no ser lo bastante fuerte.

**Bloqueo y siguiente paso.** Para q = 199999 el conjunto truncado tiene más de 5 por 10 elevado a 32 estados, incluso contando sólo una subfamilia antes de filtrar los de coste nulo. La enumeración directa supera los recursos disponibles. No se contrató una GPU en esta ronda. El siguiente experimento es agrupar los estados según la parte 13-lisa y la distribución de los divisores restantes módulo 15015, empezando en q = 101. Hay que comparar la pérdida de esa agrupación con un cálculo directo en el tramo ya certificado y explorar una cota uniforme sobre los prefijos de las 28 clases.

### Tercer envío externo

Erdős Problem a Day confirmó la recepción de la ampliación del problema 273 con la referencia `QQRX3N`, en cola para evaluación. Se presentó como resultado parcial, firmado por Fahd Afwallah, con permiso de publicación y declaración del trabajo de Codex y sus subagentes. Se indicaron las referencias previas `8SCTEX` y `UTZXCH`. El envío enlaza la [revisión pública exacta](https://github.com/srfahd/erdos-273/tree/e768859fb45475d4aeb079ee273c9133a3a64a60) y los textos DEGREE.md, SMOOTH.md, reduction/README.md y PROOF.md de esa revisión. El [enlace previsto](https://erdosproblemaday.com/submission/qqrx3n) dependerá de que se publique. El acuse confirma que el envío llegó. El veredicto sigue pendiente.

## 22 de diciembre de 2026 · Costes desde 101

Desde `feat/reduccion-global` sincronizada se abrió `feat/colas-por-filas`. La disposición de [28 clases](reduction/rows/README.md) deja el objetivo suficiente 0,011835 para las etapas de 101 a 200.000. La misma estimación local que prioriza el tipo B parece viable en dos experimentos de Sobol. La sustitución de la primalidad por una densidad impide fiarse del margen. El plan es separar la parte 7-lisa, agrupar el resto por Ω con multiplicidad, integrar exactamente la cota dominante y seleccionar estados con probabilidades proporcionales a ella. Una segunda aplicación de Jensen sobre subconjuntos de divisores permite comprobar la compositividad con un número acotado de operaciones. El objetivo es determinar si hay margen real para una prueba determinista. Un contraste probabilístico no cerraría la pregunta de existencia.

### Contraste fijado antes de la muestra

El piloto de 8.000 pruebas arrojó 0,0103722. En la nueva muestra se usarán 131.072 celdas independientes de 256 bits bajo el modelo de bits uniformes, 384 divisores por estado o todos si hay menos, y rechazo sólo cuando el producto de los factores 1 + umbral − puntuación alcance 2^128. El umbral es (0,011835 − error de omisión) dividido entre la masa dominante y redondeado hacia abajo en unidades de 10^−12. Se anotará el resultado de esta ejecución aunque sea inconcluso. Las celdas que cortan una frontera de la distribución se cobrarán enteras. Esta prueba contrasta la hipótesis de que el coste local de 101 a 200.000 en la disposición estudiada alcanza 0,011835. Se conserva la cinta para repetir el cálculo.

El [ensayo fijado](checks/test-first.txt) estima 0,0109884271 y alcanza un producto de aproximadamente 2^92,87. Resultado inconcluso al umbral fijado de 2^128. Se conserva toda la primera [cinta](reduction/test/draws.bin). La ampliación usará 131.072 muestras adicionales independientes, con 1.536 divisores en lugar de 384 si hay suficientes. Se continuarán las multiplicaciones a partir del producto anterior, sin descartar resultados, con la misma hipótesis, el mismo umbral y la misma regla. Su validez secuencial se sigue de que bajo la hipótesis nula cada factor tiene esperanza condicional a lo sumo uno incluso al elegir la cantidad de divisores en función del pasado.

### Resultado de la ampliación y alcance

En [las 262.144 observaciones acumuladas](checks/test-combined.txt), la estimación es 0,010832643829378708. El contraste rechaza el coste local de 0,011835 o más. La [inversión](checks/test-inverted.txt) da un extremo superior unilateral de **0,011540433** para el mismo coste. El riesgo de error del procedimiento es como máximo 2^−128 suponiendo bits independientes y uniformes. Las cintas obtenidas del sistema operativo hacen reproducible el cálculo. No demuestran esa hipótesis. Es un resultado estadístico sobre una disposición. La [demostración de la reducción a una esperanza acotada](reduction/test/README.md) distingue la parte exacta de la estimación. Una segunda ejecución produjo los mismos enteros y se contrastaron separadamente 516 costes y 3.954 selecciones con aritmética racional. El contraste secuencial incluye toda la primera muestra.

### Avances deterministas

* El [cambio a doce filas entre 11 y 37](reduction/twelve/README.md) conserva la misma medida y reduce el coste de las ocho primeras etapas a 0,0598318222. Las variantes exploratorias con 18, 30 y 42 filas empeoraban. Hasta 97 el coste es ahora 0,0765080838 y la masa restante supera 0,01429817 para esta disposición. El revisor reprodujo las 108 filas y comprobó 4.423 estados.
* La [criba por fases](reduction/tail/phase.md) incluyó el primo 17 y conservó la distribución de los divisores de la parte cuadrado-libre entre 19 y 499. La [cola verificada](checks/phase.txt) desde 200.000 cuesta menos de 0,000481 para todas las disposiciones con estos multiplicadores. Desde 4300 cuesta 0,018019, todavía por encima del objetivo. Para la disposición estudiada bastan 0,013791 en las etapas truncadas de 101 a 200.000, o 0,013817 si se incluyen todas las potencias y estados en esas etapas. La [cota dual](reduction/dual/README.md) muestra que el mínimo del programa original desde 101 hasta 997 ya consume al menos 0,00549324980908840.
* El [teorema condicional](reduction/mixed/README.md) trata la disposición concreta de 28 clases. Se construye la medida prescindiendo de los módulos cuyo mayor factor primo q está entre 101 y 200.000 y que tienen dos o más primos distintos adicionales mayores que 7. Para el resto del tramo intermedio se aplica Jensen sobre una sola potencia y se usa una criba módulo 105 a partir de 998. El coste es inferior a 0,001568. Para las excepciones se suman los mayores costes individuales ponderados fuera de las 28 clases reales. Con 6.959 excepciones el coste combinado del tramo queda en 0,01183430948. Con las mejoras de las etapas tempranas y de la cola se excluyen incluso 10.023, con margen positivo de 1,6719 por 10 elevado a −8. Cualquier cobertura que contenga esa disposición requeriría **10.024** o más. La [comparación racional](checks/mixed.txt) da también 1.120 de ellas con q hasta 10.000. Las cuentas de los seis intervalos son acumulativas. La demostración no utiliza el resultado del muestreo.
* La revisión adversarial interna reprodujo las notas por separado y la combinación final, incluidas las omisiones, los redondeos y el uso de una medida distinta para cada intervalo. Una segunda criba reprodujo las 10.648 penalizaciones retenidas. La suma de los costes individuales deja de probar la contradicción al pasar a 10.024. No quedan objeciones internas abiertas. La revisión externa sigue pendiente.
* Se revisó de nuevo GitHub, incluyendo [Vibe Mathing](https://github.com/vibemathing/problem-um-ep-273-erd-s-problem-273-3b1201fb), [idealombrer](https://github.com/idealombrer/erdos-273-covering-pm1) y los proyectos citados arriba. No se encontró una solución completa convincente. La consulta no certifica prioridad.

**Bloqueo y próximo paso.** No tenemos la desigualdad determinista para la lista completa de productos de dos o más primos previos grandes, ni una reducción de las demás disposiciones a las 28 clases elegidas. Conservar al menos dos potencias de y en la suma de Jensen y calcular el coste de cada pareja mediante diferencias de las leyes conjuntas ya usadas en la cota dual. Empezar por q=101 y contrastar el margen exacto frente al de cobrar cada excepción por separado. La segunda tarea es dar cotas por prefijo al variar los residuos de las 28 clases. No se activó RunPod durante esta ronda. Los cálculos de esta reducción se completaron en CPU.

### Envío del teorema condicional

Erdős Problem a Day confirmó la recepción de la ampliación de `QQRX3N` con el código **SJ444F** para el problema 273. Se remitió la [versión pública fijada](https://github.com/srfahd/erdos-273/tree/3833da0376dd8458f90b961dc77d9b6b27271054), con el enunciado condicional, la prueba de la cola, el registro de los cálculos y el experimento estadístico separado. Se indicó el caso de las 28 clases concretas y que el problema general continúa abierto. Se firmó como Fahd Afwallah, se declaró la intervención de Codex y sus subagentes y se dio permiso de publicación. La evaluación está pendiente. [Página prevista si se publica](https://erdosproblemaday.com/submission/sj444f).

## 22 de diciembre de 2026 · Productos de dos primos anteriores

Desde `feat/colas-por-filas` sincronizada se trabaja en `feat/pares-uniformes`. Se volvió a consultar el catálogo y la búsqueda de repositorios en GitHub. La nota de idealombrer cubre un rango finito y no se encontró un cierre. Se quiere conservar **todas** las partes grandes de la forma 1, potencia de primo o producto de potencias de dos primos distintos, antes del mayor factor q. La cota de TRIPLES.md para las parejas se limitaba a una parte pequeña que era potencia de dos. Extenderla directamente con multiplicador 2 parece demasiado caro. Se estudiarán por separado el coste del intervalo de 101 en adelante sin ninguna información de los residuos, el coste en la disposición anterior y el problema de controlar las primeras etapas al variar el núcleo.

Para r potencias presentes se promedia la contribución de cada pareja sumando a la base r/2 veces ambos términos individuales y r(r−1)/2 veces el producto. Si las potencias son de un mismo primo, el término del producto es cero. Las sumas dentro del promedio reconstruyen la carga de grado dos, de modo que se puede aplicar convexidad antes de integrar. El siguiente paso es sumar sobre las leyes conjuntas exactas con redondeos hacia arriba.

### Cálculo determinista con parejas, de 101 a 997

En `reduction/pairs/pairs.cpp` se convolucionan los recuentos con hasta dos condiciones de presencia. Se suman juntas las potencias no cribadas mediante la esperanza de su número multiplicada por r−1. Se evalúan dos conjuntos de pesos sobre la misma función de los divisores 7-lisos. La primera columna ignora todos los residuos. En la segunda se incorporan los precios de la disposición de 28 clases. Se contabilizan todas las potencias y las colas. La [tabla de las 143 etapas](checks/pairs.txt) da cotas respectivas 0,0084009238904619 y 0,0074814588489611. El control de q=101 con corte 1200 y potencias cribadas hasta 169 por fracciones exactas dio cuatro diferencias positivas menores que 5 por 10 elevado a −13.

Quedan por revisar la criba para q superior a 997 y el ensamblaje. Para buscar una contradicción en la disposición estudiada se aplicará el cobro individual sólo a módulos con tres primos anteriores distintos mayores que 7, cribando hasta dos mil millones. Sigue siendo necesario controlar esas excepciones sin límite de número para el caso completo.
