# -*- coding: utf-8 -*-
"""
Created on Wed Apr 22 14:15:02 2026

@author: mdiazvillas
"""

import serial
import time

# Configura el puerto serial
# Cambia 'COM3' por el puerto donde esté conectado tu Arduino (en Windows puede ser COM1, COM2, etc.)
# En Linux o Mac puede ser algo como '/dev/ttyUSB0' o '/dev/ttyACM0'.
arduino = serial.Serial('COM3', 9600)  # Asegúrate de que el puerto sea el correcto
time.sleep(2)  # Tiempo de espera para que el Arduino se inicie

# Función para leer y procesar los datos
def read_data():
    while True:
        if arduino.in_waiting > 0:  # Verifica si hay datos disponibles
            line = arduino.readline().decode('utf-8').strip()  # Lee una línea y la decodifica
            data = line.split(",")  # Divide los datos usando la coma como separador
            if len(data) == 3:
                try:
                    temp_dht = float(data[0])  # Temperatura del DHT11
                    temp_tmp36 = float(data[1])  # Temperatura del TMP36
                    humedad = float(data[2])  # Humedad del DHT11
                    print(f"Temperatura DHT11: {temp_dht} °C")
                    print(f"Temperatura TMP36: {temp_tmp36} °C")
                    print(f"Humedad: {humedad} %")
                except ValueError:
                    print("Error al leer los datos")
            else:
                print("Datos incompletos")
        time.sleep(1)

# Ejecutar la función
read_data()