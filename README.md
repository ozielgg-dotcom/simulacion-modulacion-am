
# Simulación de Modulación en Amplitud (AM) en Python

Este proyecto implementa un sistema básico de modulación en amplitud (AM) para analizar el comportamiento de una señal en los dominios del tiempo y la frecuencia, evaluando el impacto del ruido, la atenuación y la distorsión.

## Requisitos
* Python 3.x
* NumPy (`pip install numpy`)
* Matplotlib (`pip install matplotlib`)

## Estructura del Código
1. **Generación de señales:** Señal mensaje (100 Hz) y portadora (1000 Hz).
2. **Modulación AM:** Implementación con índice de modulación $m = 0.8$.
3. **Análisis espectral:** Uso de la Transformada Rápida de Fourier (FFT) para identificar la portadora y las bandas laterales (900 Hz y 1100 Hz).
4. **Simulación de canal:** Evaluación ante ruido blanco gaussiano (AWGN), atenuación y sobremodulación ($m = 1.5$).

## Resultados
El script genera automáticamente las gráficas comparativas en el dominio del tiempo y frecuencia.
