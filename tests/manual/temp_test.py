#!/usr/bin/env python3
"""
Script de prueba para verificar la obtención de datos
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'scripts'))

from adaptador_noaa import obtener_datos_reales

def test_datos():
    datos = obtener_datos_reales()
    if not datos:
        print('Sin datos reales de NOAA (red o fuente no disponible)')
        return
    print("Datos obtenidos:")
    for key, value in datos.items():
        print(f"  {key}: {value}")
    
    # Probar el formato que espera el sistema principal
    datos_formateados = {
        'llamaradas_m': datos['llamaradas_m'],
        'llamaradas_x': datos['llamaradas_x'],
        'indice_kp': datos['indice_kp'],
        'viento_velocidad': datos['velocidad_viento_solar'],
        'viento_densidad': datos['densidad_viento_solar'],
        'protones_10mev': datos['protones_10mev'],
        'protones_100mev': datos['protones_100mev'],
        'riesgo': datos['riesgo_solar'] / 100.0,
        'fuente': datos['fuente']
    }
    
    print("\nDatos formateados para sistema principal:")
    for key, value in datos_formateados.items():
        print(f"  {key}: {value}")

if __name__ == "__main__":
    test_datos()
