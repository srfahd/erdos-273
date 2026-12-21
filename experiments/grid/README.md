# Una disposición adversa para el cálculo con 400 direcciones

El resultado es una estimación numérica salvo la cuenta de clases pequeñas con aritmética exacta. No es una cota certificada del juego, una obstrucción para todo multiplicador ni un contraejemplo a la conjetura de Erdős.

## Reproducción

Ejecutar desde `experiments/grid`.

```sh
python3 small.py
uv run --python 3.13 --with numpy --with scipy python samples.py
clang++ -O3 -std=c++17 -ftrapv experiment.cpp -o experiment
for arr in arr0 arr1; do
    ./experiment "$arr" 0 0 | tail -1
    ./experiment "$arr" 0 97 | tail -1
    ./experiment "$arr" 1 197 | tail -1
done
```

El segundo total después de `cumulative` es la estimación agregada con el juego. Cada fila usa 32768 muestras de Sobol aleatorizadas, con semillas 5555 y 5556. Los resultados pueden diferir en la última cifra por redondeo o por desempate de la ordenación.

| Multiplicadores y último q con d hasta 40000 | Semilla 5555 | Semilla 5556 |
|---|---:|---:|
| 0 0 | 0.09496523 | 0.09484304 |
| 0 97 | 0.09269578 | 0.09259031 |
| 1 197 | 0.09226471 | 0.09214962 |

El programa usa q hasta 997. El perfil 0 fija c=20/13 para todos los primos desde 11. El perfil 1 sustituye los ocho primeros multiplicadores por (1.48,1.49,1.52,1.47,1.61,1.59,1.57,1.60). Hasta el q indicado en el último argumento se comparte dirección para cada módulo d q^e con d≤40000 y q^e≤200000, respetando un tope de 40000 claves por q. Para los primos posteriores solo se comparte con d≤400 y e=1. Al agotar las claves se cobra el máximo en cada estado local. Para q≤53 se usan 32 iteraciones del juego en el primer tramo o 25 en el segundo, luego 9 hasta q=97, 3 hasta q=197 y una desde q=199.

La prueba adicional para 1009≤q≤4300 del perfil 1 y dirección compartida hasta 400 da 0.00049037 usando 32768 muestras independientes de la primera tanda.

```sh
uv run --python 3.13 --with numpy --with scipy python -c 'from scipy.stats import qmc; import numpy as np; a=qmc.Sobol(610,scramble=True,seed=5566).random_base2(15); (a.T*2**31).astype(np.uint32).tofile("arr2")'
./experiment arr2 1 -1 | tail -1
```

## Disposición

Los 16 módulos de `small.py` usan (0,1,1,9,2,5,15,11,14,27,26,18,10,65,78,53). Los ocho divisores (180,210,240,280,336,420,630,1008) usan (123,192,22,230,330,318,503,954). Para (96,108,100,196) se fijan respectivamente los residuos (10,17,19,14) módulo (48,36,20,28) y el dígito superior cero en cada primo (2,3,5,7). Cada dígito adicional puede renombrarse por separado. Los pesos sobre los residuos módulo 6 son (1,0,1,0.8536,1,0.8536). El peso nulo corresponde a la clase ya cubierta de residuo 1 módulo 6.

La masa disponible tras cobrar los otros módulos 7-lisos individualmente y descontar un bosque de 39 aristas vale 0.09413741286173051. El programa de la cuenta pequeña adapta `experiments/forest.py` del proyecto. Incluye todas las clases elegibles 7-lisas hasta 10^8 y la cola de todos los pares 7-lisos, que cuesta 0.000006857982. La parte pequeña usa enteros y fracciones, sin auditoría externa. El archivo `samples.py` comprime directamente los dígitos en un período 1058400.

La búsqueda usó un filtro de recocido simulado, con pagos de otras dos disposiciones fijos y agrupación de módulos por similitud de direcciones. Se reajustaron los cinco pesos libres por programación lineal sobre pagos fijos. Por último se recalculó el juego con los pesos específicos. El ajuste no garantiza el óptimo global.

## Qué habría que certificar

Para cada q y cada estado T de las valoraciones de dígitos externos a la rejilla, se consideran las clases d q^e con d divisor de 6T. Si Z es la suma de q^(-e), se asignan pagos h_m entre 0 y c q^(-e) cuya suma es max(0,1+c(Z−1)). Al eliminar una clase, el presupuesto necesario baja en c q^(-e) hasta llegar a cero y el pago eliminado nunca supera c q^(-e). Por ello el coste local de cualquier subconjunto queda cubierto por la suma de sus pagos. Se suman primero los pagos ponderados de todos los T para cada módulo antes de maximizar la dirección módulo gcd(6,d). El juego solo busca una elección barata de pagos. La validez no depende de la convergencia si se verifica la restricción local para todos los estados.

Un certificado debería fijar las frecuencias adversarias como enteros y usarlas para repartir el presupuesto en cada estado, sin volver a optimizar. Congelar además los módulos d q^e hasta la cota elegida permite guardar matrices por módulo y por cada una de las 135 capas del núcleo comprimido. Para las demás clases se conserva la relajación mediante máximos por estado. Aún hay que justificar exactamente la suma sobre T, las cotas para las colas y el descarte de todas las demás fases. Las muestras no dan garantía de precisión. El cálculo de primalidad para enteros mayores que 10^8 emplea una aproximación por densidad y se omiten potencias superiores. Estas fuentes de error no quedan medidas por las dos semillas.
