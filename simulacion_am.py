import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. DEFINICIÓN DE PARÁMETROS Y SEÑALES
# ==========================================
fs = 10000          # Frecuencia de muestreo (Hz)
t = np.linspace(0, 0.05, int(fs * 0.05), endpoint=False) # Vector de tiempo (50 ms)

# Señal de información (Mensaje de baja frecuencia)
fm = 100            # Frecuencia del mensaje (100 Hz)
Am = 1.0            # Amplitud del mensaje
mensaje = Am * np.cos(2 * np.pi * fm * t)

# Señal Portadora (Alta frecuencia)
fc = 1000           # Frecuencia de la portadora (1000 Hz)
Ac = 1.0            # Amplitud de la portadora
portadora = Ac * np.cos(2 * np.pi * fc * t)

# ==========================================
# 2. IMPLEMENTACIÓN DE LA MODULACIÓN AM
# ==========================================
# Ecuación AM estándar: s(t) = Ac * [1 + m * cos(2*pi*fm*t)] * cos(2*pi*fc*t)
m = 0.8             # Índice de modulación (0 < m <= 1 para evitar distorsión)
am_normal = Ac * (1 + m * (mensaje / Am)) * np.cos(2 * np.pi * fc * t)

# ==========================================
# 3. ESCENARIOS: RUIDO, ATENUACIÓN Y DISTORSIÓN
# ==========================================
# Escenario A: Ruido Blanco Gaussiano (AWGN)
np.random.seed(42)
ruido = np.random.normal(0, 0.3, len(t)) # Media 0, desviación estándar 0.3
am_con_ruido = am_normal + ruido

# Escenario B: Atenuación en el canal (Pérdida del 60% de amplitud)
factor_atenuacion = 0.4
am_atenuada = am_normal * factor_atenuacion

# Escenario C: Distorsión por sobremodulación (m > 1) y recorte (clipping)
m_sobre = 1.5       # Índice mayor a 1 invierte la fase de la envolvente
am_sobremodulada = Ac * (1 + m_sobre * (mensaje / Am)) * np.cos(2 * np.pi * fc * t)
am_distorsionada = np.clip(am_sobremodulada, -1.5, 1.5) # Recorte por saturación

# ==========================================
# 4. FUNCIÓN PARA ANÁLISIS EN FRECUENCIA (FFT)
# ==========================================
def calcular_espectro(senal, fs):
    n = len(senal)
    frecuencias = np.fft.rfftfreq(n, 1/fs)
    magnitud = np.abs(np.fft.rfft(senal)) / n * 2
    return frecuencias, magnitud

# ==========================================
# 5. VISUALIZACIÓN DE RESULTADOS
# ==========================================
# Figura 1: Dominio del Tiempo (Proceso de Modulación)
plt.figure(figsize=(12, 8))

plt.subplot(3, 1, 1)
plt.plot(t * 1000, mensaje, color='blue')
plt.title('1. Señal de Información (Mensaje - 100 Hz)')
plt.ylabel('Amplitud (V)')
plt.grid(True)

plt.subplot(3, 1, 2)
plt.plot(t * 1000, portadora, color='orange')
plt.title('2. Señal Portadora (1000 Hz)')
plt.ylabel('Amplitud (V)')
plt.grid(True)

plt.subplot(3, 1, 3)
plt.plot(t * 1000, am_normal, color='green')
plt.title(f'3. Señal Modulada en AM (m = {m})')
plt.xlabel('Tiempo (ms)')
plt.ylabel('Amplitud (V)')
plt.grid(True)

plt.tight_layout()
plt.savefig('1_modulacion_tiempo.png', dpi=300)
plt.show()

# Figura 2: Dominio de la Frecuencia (Espectro AM)
f_am, mag_am = calcular_espectro(am_normal, fs)
f_ruido, mag_ruido = calcular_espectro(am_con_ruido, fs)

plt.figure(figsize=(12, 6))

plt.subplot(2, 1, 1)
plt.plot(f_am, mag_am, color='green')
plt.xlim(0, 2000)
plt.title('Espectro de Frecuencia: Señal AM Ideal (Portadora en 1000 Hz, Bandas laterales en 900 y 1100 Hz)')
plt.ylabel('Magnitud')
plt.grid(True)

plt.subplot(2, 1, 2)
plt.plot(f_ruido, mag_ruido, color='red')
plt.xlim(0, 2000)
plt.title('Espectro de Frecuencia: Señal AM con Ruido (Piso de ruido elevado)')
plt.xlabel('Frecuencia (Hz)')
plt.ylabel('Magnitud')
plt.grid(True)

plt.tight_layout()
plt.savefig('2_espectro_frecuencia.png', dpi=300)
plt.show()

# Figura 3: Comparación de Escenarios Adversos (Tiempo)
plt.figure(figsize=(12, 8))

plt.subplot(3, 1, 1)
plt.plot(t * 1000, am_con_ruido, color='red')
plt.title('Escenario A: Señal AM con Ruido (Deformación de la envolvente)')
plt.ylabel('Amplitud (V)')
plt.grid(True)

plt.subplot(3, 1, 2)
plt.plot(t * 1000, am_atenuada, color='purple')
plt.title('Escenario B: Señal AM Atenuada (Factor 0.4 - Pérdida de potencia)')
plt.ylabel('Amplitud (V)')
plt.grid(True)

plt.subplot(3, 1, 3)
plt.plot(t * 1000, am_distorsionada, color='brown')
plt.title('Escenario C: Señal AM Distorsionada (Sobremodulación m=1.5 y Recorte)')
plt.xlabel('Tiempo (ms)')
plt.ylabel('Amplitud (V)')
plt.grid(True)

plt.tight_layout()
plt.savefig('3_escenarios_adversos.png', dpi=300)
plt.show()
