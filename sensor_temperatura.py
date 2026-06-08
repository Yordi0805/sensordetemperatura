import cv2
import numpy as np
import random
from datetime import datetime

# ==============================
# CONFIGURACIÓN
# ==============================
LIMITE_TEMPERATURA = 25.0
historial_temperatura = []
historial_tiempo = []

def obtener_temperatura():
    """
    Simula la lectura de temperatura.
    En un proyecto real, aquí se leería el sensor desde Arduino o ESP32.
    """
    temperatura = random.uniform(18, 32)
    return round(temperatura, 2)

def predecir_riesgo(historial):
    """
    Modelo ML ligero simulado.
    Usa el promedio de las últimas 5 lecturas.
    """
    if len(historial) < 5:
        return "Analizando..."

    ultimos_valores = historial[-5:]
    promedio = sum(ultimos_valores) / len(ultimos_valores)

    if promedio > LIMITE_TEMPERATURA:
        return "RIESGO ALTO"
    else:
        return "RIESGO BAJO"

def dibujar_grafico(pantalla, historial):
    """
    Dibuja un gráfico de temperatura con mejor estilo visual.
    """
    x_inicio = 60
    y_inicio = 500
    ancho = 680
    alto = 190

    temp_min = 15
    temp_max = 35

    # ==============================
    # PANEL DEL GRÁFICO
    # ==============================
    cv2.rectangle(
        pantalla,
        (x_inicio - 20, y_inicio - 55),
        (x_inicio + ancho + 25, y_inicio + alto + 35),
        (25, 25, 35),
        -1
    )

    cv2.rectangle(
        pantalla,
        (x_inicio - 20, y_inicio - 55),
        (x_inicio + ancho + 25, y_inicio + alto + 35),
        (90, 90, 110),
        2
    )

    # Título
    cv2.putText(
        pantalla,
        "Historial de temperatura en tiempo real",
        (x_inicio, y_inicio - 25),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (255, 255, 255),
        2
    )

    # ==============================
    # FONDO DEL ÁREA DEL GRÁFICO
    # ==============================
    cv2.rectangle(
        pantalla,
        (x_inicio, y_inicio),
        (x_inicio + ancho, y_inicio + alto),
        (18, 18, 28),
        -1
    )

    # Calcular línea del límite
    y_limite = int(
        y_inicio + alto - ((LIMITE_TEMPERATURA - temp_min) / (temp_max - temp_min)) * alto
    )

    # Zona segura
    cv2.rectangle(
        pantalla,
        (x_inicio, y_limite),
        (x_inicio + ancho, y_inicio + alto),
        (20, 55, 35),
        -1
    )

    # Zona de alerta
    cv2.rectangle(
        pantalla,
        (x_inicio, y_inicio),
        (x_inicio + ancho, y_limite),
        (45, 25, 25),
        -1
    )

    # Marco del gráfico
    cv2.rectangle(
        pantalla,
        (x_inicio, y_inicio),
        (x_inicio + ancho, y_inicio + alto),
        (180, 180, 180),
        2
    )

    # ==============================
    # CUADRÍCULA
    # ==============================
    for i in range(1, 5):
        y = y_inicio + int((alto / 5) * i)
        cv2.line(
            pantalla,
            (x_inicio, y),
            (x_inicio + ancho, y),
            (55, 55, 70),
            1
        )

    for i in range(1, 10):
        x = x_inicio + int((ancho / 10) * i)
        cv2.line(
            pantalla,
            (x, y_inicio),
            (x, y_inicio + alto),
            (45, 45, 60),
            1
        )

    # ==============================
    # LÍNEA DEL LÍMITE
    # ==============================
    cv2.line(
        pantalla,
        (x_inicio, y_limite),
        (x_inicio + ancho, y_limite),
        (0, 255, 255),
        2
    )

    cv2.putText(
        pantalla,
        f"Limite {LIMITE_TEMPERATURA} C",
        (x_inicio + ancho - 150, y_limite - 8),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (0, 255, 255),
        2
    )

    # Etiquetas laterales
    cv2.putText(
        pantalla,
        "35 C",
        (x_inicio - 50, y_inicio + 8),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.45,
        (220, 220, 220),
        1
    )

    cv2.putText(
        pantalla,
        "25 C",
        (x_inicio - 50, y_limite + 5),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.45,
        (220, 220, 220),
        1
    )

    cv2.putText(
        pantalla,
        "15 C",
        (x_inicio - 50, y_inicio + alto),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.45,
        (220, 220, 220),
        1
    )

    if len(historial) < 2:
        return

    # ==============================
    # PUNTOS DEL GRÁFICO
    # ==============================
    puntos = []

    for i, temp in enumerate(historial):
        x = int(x_inicio + (i / (len(historial) - 1)) * ancho)

        y = int(
            y_inicio + alto - ((temp - temp_min) / (temp_max - temp_min)) * alto
        )

        # Evitar que se salga del gráfico
        y = max(y_inicio, min(y, y_inicio + alto))

        puntos.append((x, y))

    # Sombra de la línea
    for i in range(1, len(puntos)):
        cv2.line(
            pantalla,
            puntos[i - 1],
            puntos[i],
            (0, 0, 0),
            6
        )

    # Línea principal
    for i in range(1, len(puntos)):
        if historial[i] > LIMITE_TEMPERATURA:
            color_linea = (0, 80, 255)
        else:
            color_linea = (0, 220, 120)

        cv2.line(
            pantalla,
            puntos[i - 1],
            puntos[i],
            color_linea,
            3
        )

    # Puntos
    for i, punto in enumerate(puntos):
        if historial[i] > LIMITE_TEMPERATURA:
            color_punto = (0, 0, 255)
        else:
            color_punto = (0, 255, 120)

        cv2.circle(pantalla, punto, 6, (0, 0, 0), -1)
        cv2.circle(pantalla, punto, 4, color_punto, -1)

    # ==============================
    # TEMPERATURA ACTUAL
    # ==============================
    temp_actual = historial[-1]
    punto_actual = puntos[-1]

    cv2.circle(pantalla, punto_actual, 10, (255, 255, 255), 2)

    cv2.putText(
        pantalla,
        f"{temp_actual} C",
        (punto_actual[0] - 35, punto_actual[1] - 18),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (255, 255, 255),
        2
    )

    # Leyenda
    cv2.circle(
        pantalla,
        (x_inicio + 20, y_inicio + alto + 25),
        6,
        (0, 255, 120),
        -1
    )

    cv2.putText(
        pantalla,
        "Normal",
        (x_inicio + 35, y_inicio + alto + 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (230, 230, 230),
        1
    )

    cv2.circle(
        pantalla,
        (x_inicio + 125, y_inicio + alto + 25),
        6,
        (0, 0, 255),
        -1
    )

    cv2.putText(
        pantalla,
        "Alerta",
        (x_inicio + 140, y_inicio + alto + 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (230, 230, 230),
        1
    )

def dibujar_tabla(pantalla, temperaturas, tiempos):
    """
    Dibuja una tabla con las últimas lecturas de temperatura.
    """
    x = 780
    y = 120
    ancho = 380
    alto_fila = 35

    cv2.putText(
        pantalla,
        "Tabla de lecturas",
        (x, y - 25),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )

    # Encabezado
    cv2.rectangle(
        pantalla,
        (x, y),
        (x + ancho, y + alto_fila),
        (70, 70, 90),
        -1
    )

    cv2.rectangle(
        pantalla,
        (x, y),
        (x + ancho, y + alto_fila),
        (255, 255, 255),
        1
    )

    cv2.putText(
        pantalla,
        "N",
        (x + 15, y + 24),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (255, 255, 255),
        2
    )

    cv2.putText(
        pantalla,
        "Hora",
        (x + 70, y + 24),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (255, 255, 255),
        2
    )

    cv2.putText(
        pantalla,
        "Temp.",
        (x + 190, y + 24),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (255, 255, 255),
        2
    )

    cv2.putText(
        pantalla,
        "Estado",
        (x + 280, y + 24),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (255, 255, 255),
        2
    )

    ultimas_temp = temperaturas[-10:]
    ultimos_tiempos = tiempos[-10:]

    for i, temp in enumerate(ultimas_temp):
        fila_y = y + alto_fila * (i + 1)

        if temp > LIMITE_TEMPERATURA:
            color_texto = (0, 80, 255)
            estado = "ALTA"
            color_fondo = (35, 25, 25)
        else:
            color_texto = (0, 255, 120)
            estado = "OK"
            color_fondo = (25, 35, 30)

        cv2.rectangle(
            pantalla,
            (x, fila_y),
            (x + ancho, fila_y + alto_fila),
            color_fondo,
            -1
        )

        cv2.rectangle(
            pantalla,
            (x, fila_y),
            (x + ancho, fila_y + alto_fila),
            (120, 120, 120),
            1
        )

        cv2.putText(
            pantalla,
            str(i + 1),
            (x + 15, fila_y + 24),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (255, 255, 255),
            1
        )

        cv2.putText(
            pantalla,
            ultimos_tiempos[i],
            (x + 70, fila_y + 24),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (255, 255, 255),
            1
        )

        cv2.putText(
            pantalla,
            f"{temp} C",
            (x + 190, fila_y + 24),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            color_texto,
            2
        )

        cv2.putText(
            pantalla,
            estado,
            (x + 280, fila_y + 24),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            color_texto,
            2
        )

# ==============================
# PROGRAMA PRINCIPAL
# ==============================

while True:
    # Crear pantalla principal
    pantalla = np.zeros((760, 1200, 3), dtype=np.uint8)

    # Fondo general
    pantalla[:] = (12, 12, 20)

    # Obtener temperatura
    temperatura = obtener_temperatura()
    hora_actual = datetime.now().strftime("%H:%M:%S")

    historial_temperatura.append(temperatura)
    historial_tiempo.append(hora_actual)

    # Guardar solo los últimos 20 valores
    if len(historial_temperatura) > 20:
        historial_temperatura.pop(0)
        historial_tiempo.pop(0)

    # Verificar temperatura
    if temperatura > LIMITE_TEMPERATURA:
        estado = "ALERTA: TEMPERATURA ALTA"
        color_estado = (0, 0, 255)
        recomendacion = "Revisar ventilacion o enfriamiento"
    else:
        estado = "TEMPERATURA NORMAL"
        color_estado = (0, 255, 120)
        recomendacion = "Mantener monitoreo constante"

    # Predicción ligera
    riesgo = predecir_riesgo(historial_temperatura)

    # ==============================
    # PANEL SUPERIOR
    # ==============================
    cv2.rectangle(
        pantalla,
        (40, 25),
        (1160, 90),
        (25, 25, 38),
        -1
    )

    cv2.rectangle(
        pantalla,
        (40, 25),
        (1160, 90),
        (90, 90, 120),
        2
    )

    cv2.putText(
        pantalla,
        "SISTEMA DE MONITOREO DE TEMPERATURA",
        (70, 65),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.9,
        (255, 255, 255),
        2
    )

    # ==============================
    # INFORMACIÓN PRINCIPAL
    # ==============================
    cv2.rectangle(
        pantalla,
        (40, 110),
        (740, 430),
        (25, 25, 35),
        -1
    )

    cv2.rectangle(
        pantalla,
        (40, 110),
        (740, 430),
        (90, 90, 110),
        2
    )

    cv2.putText(
        pantalla,
        f"Temperatura actual: {temperatura} C",
        (70, 160),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.1,
        (255, 255, 255),
        2
    )

    cv2.putText(
        pantalla,
        f"Hora de lectura: {hora_actual}",
        (70, 210),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (200, 200, 200),
        2
    )

    cv2.putText(
        pantalla,
        f"Limite permitido: {LIMITE_TEMPERATURA} C",
        (70, 255),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (200, 200, 200),
        2
    )

    cv2.putText(
        pantalla,
        estado,
        (70, 320),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        color_estado,
        3
    )

    cv2.putText(
        pantalla,
        f"Prediccion ML ligera: {riesgo}",
        (70, 370),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 0),
        2
    )

    cv2.putText(
        pantalla,
        f"Accion: {recomendacion}",
        (70, 410),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (255, 255, 255),
        2
    )

    # Dibujar gráfico y tabla
    dibujar_grafico(pantalla, historial_temperatura)
    dibujar_tabla(pantalla, historial_temperatura, historial_tiempo)

    # Texto de salida
    cv2.putText(
        pantalla,
        "Presiona ESC o cierra con X para salir",
        (60, 735),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (180, 180, 180),
        2
    )

    # Mostrar ventana
    cv2.imshow("Sensor de Temperatura - OpenCV", pantalla)

    # Actualizar cada 1 segundo
    tecla = cv2.waitKey(1000)

    # Salir con ESC
    if tecla == 27:
        break

    # Salir si cierras la ventana con X
    if cv2.getWindowProperty("Sensor de Temperatura - OpenCV", cv2.WND_PROP_VISIBLE) < 1:
        break

cv2.destroyAllWindows()