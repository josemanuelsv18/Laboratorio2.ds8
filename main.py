#!/usr/bin/env python3
"""
Sistema de Simulación de Dispositivos IoT
==========================================

Este sistema demuestra los principios de POO implementando:
- Clase base abstracta con herencia
- Encapsulación con atributos privados y métodos getter
- Polimorfismo mediante el método procesar_datos()
- Función recursiva para monitoreo de ciclos
- Funciones de orden superior
- Uso de funciones built-in: len(), max(), min(), sum(), sorted()
- Funciones lambda para filtrado y transformación

Autor: Sistema de Gestión IoT
Fecha: 2025
"""

import time
import random
from sistema_gestion import SistemaGestionIoT
from sensor_temperatura import SensorTemperatura
from sensor_movimiento import SensorMovimiento
from camara import Camara

def mostrar_encabezado():
    """Muestra el encabezado del sistema"""
    print("🌐" + "="*60 + "🌐")
    print("🏠        SISTEMA DE SIMULACIÓN DISPOSITIVOS IoT        🏠")
    print("🌐" + "="*60 + "🌐")
    print()

def crear_dispositivos_ejemplo():
    """Crea dispositivos de ejemplo para demostrar el sistema"""
    dispositivos = []
    
    # Crear sensores de temperatura
    temp1 = SensorTemperatura("Sensor-Sala", "Sala Principal", "TEMP-001", -5, 45)
    temp2 = SensorTemperatura("Sensor-Cocina", "Cocina", "TEMP-002", 15, 35)
    temp3 = SensorTemperatura("Sensor-Exterior", "Jardín", "TEMP-003", -10, 50)
    
    # Crear sensores de movimiento
    mov1 = SensorMovimiento("Detector-Entrada", "Puerta Principal", "MOV-001", "alta")
    mov2 = SensorMovimiento("Detector-Pasillo", "Pasillo Central", "MOV-002", "media")
    mov3 = SensorMovimiento("Detector-Garaje", "Garaje", "MOV-003", "baja")
    
    # Crear cámaras
    cam1 = Camara("Cámara-Frontal", "Entrada Principal", "CAM-001", "4K", True)
    cam2 = Camara("Cámara-Patio", "Patio Trasero", "CAM-002", "1080p", True)
    cam3 = Camara("Cámara-Interior", "Sala Principal", "CAM-003", "720p", False)
    
    dispositivos.extend([temp1, temp2, temp3, mov1, mov2, mov3, cam1, cam2, cam3])
    return dispositivos

def demostrar_herencia_y_polimorfismo(sistema):
    """Demuestra herencia y polimorfismo"""
    print("\n📋 DEMOSTRACIÓN DE HERENCIA Y POLIMORFISMO")
    print("-" * 50)
    
    for dispositivo in sistema.dispositivos:
        print(f"\n🔧 Dispositivo: {dispositivo}")
        print(f"   Clase base: {dispositivo.__class__.__bases__[0].__name__}")
        print(f"   Información: {dispositivo.obtener_informacion()}")
        
        # Demostrar polimorfismo - mismo método, diferente comportamiento
        if dispositivo.estado == "Activo":
            resultado = dispositivo.procesar_datos()
            print(f"   Procesamiento específico: {type(resultado).__name__}")

def demostrar_encapsulacion(dispositivo):
    """Demuestra encapsulación con atributos privados"""
    print(f"\n🔒 DEMOSTRACIÓN DE ENCAPSULACIÓN - {dispositivo.nombre}")
    print("-" * 50)
    
    # Acceso correcto a través de propiedades
    print(f"✅ Nombre (property): {dispositivo.nombre}")
    print(f"✅ Estado (property): {dispositivo.estado}")
    print(f"✅ Ubicación (property): {dispositivo.ubicacion}")
    
    # Intentar acceder a atributos privados (esto generaría error en uso real)
    print(f"❌ Los atributos privados como __nombre no son accesibles directamente")
    print(f"   Esto demuestra el principio de encapsulación")

def demostrar_funciones_builtin(sistema):
    """Demuestra el uso de funciones built-in"""
    print("\n📊 USO DE FUNCIONES BUILT-IN: len(), max(), min(), sum(), sorted()")
    print("-" * 65)
    
    dispositivos = sistema.dispositivos
    
    # len()
    print(f"📏 len() - Total dispositivos: {len(dispositivos)}")
    
    # Recopilar datos para análisis
    nombres = [d.nombre for d in dispositivos]
    datos_historicos = []
    for d in dispositivos:
        datos_historicos.extend(d.datos_historicos)
    
    # sorted()
    nombres_ordenados = sorted(nombres)
    print(f"🔤 sorted() - Dispositivos ordenados: {nombres_ordenados[:3]}...")
    
    if datos_historicos:
        # Para datos numéricos (ejemplo con sensores de temperatura)
        temp_sensors = [d for d in dispositivos if isinstance(d, SensorTemperatura)]
        if temp_sensors:
            todas_temperaturas = []
            for sensor in temp_sensors:
                temps = [dato['valor'] for dato in sensor.datos_historicos if isinstance(dato['valor'], (int, float))]
                todas_temperaturas.extend(temps)
            
            if todas_temperaturas:
                print(f"🌡️  max() - Temperatura máxima: {max(todas_temperaturas)}°C")
                print(f"🧊 min() - Temperatura mínima: {min(todas_temperaturas)}°C")
                print(f"➕ sum() - Suma temperaturas: {sum(todas_temperaturas)}°C")
                print(f"📈 Promedio: {sum(todas_temperaturas)/len(todas_temperaturas):.2f}°C")
    
    # len() en datos históricos
    total_datos = sum([len(d.datos_historicos) for d in dispositivos])
    print(f"📊 Total registros históricos: {total_datos}")

def demostrar_lambda_y_filter(sistema):
    """Demuestra el uso de funciones lambda"""
    print("\n🔍 USO DE FUNCIONES LAMBDA Y FILTER")
    print("-" * 40)
    
    dispositivos = sistema.dispositivos
    
    # Lambda con filter para dispositivos activos
    activos = list(filter(lambda d: d.estado == "Activo", dispositivos))
    print(f"🟢 Dispositivos activos (lambda + filter): {len(activos)}")
    
    # Lambda con map para extraer nombres
    nombres = list(map(lambda d: d.nombre, dispositivos))
    print(f"📝 Nombres extraídos (lambda + map): {nombres[:3]}...")
    
    # Lambda con filter por tipo
    temperaturas = list(filter(lambda d: isinstance(d, SensorTemperatura), dispositivos))
    movimientos = list(filter(lambda d: isinstance(d, SensorMovimiento), dispositivos))
    camaras = list(filter(lambda d: isinstance(d, Camara), dispositivos))
    
    print(f"🌡️  Sensores temperatura: {len(temperaturas)}")
    print(f"🚶 Sensores movimiento: {len(movimientos)}")
    print(f"📹 Cámaras: {len(camaras)}")
    
    # Lambda con sorted
    por_nombre = sorted(dispositivos, key=lambda d: d.nombre)
    print(f"🔤 Primer dispositivo alfabéticamente: {por_nombre[0].nombre}")

def demostrar_funcion_orden_superior(sistema):
    """Demuestra funciones que reciben otras funciones como parámetro"""
    print("\n🔧 FUNCIÓN DE ORDEN SUPERIOR")
    print("-" * 35)
    
    # Función que activa dispositivos
    def activar_dispositivo(dispositivo):
        dispositivo.activar()
        return f"Activado: {dispositivo.nombre}"
    
    # Función que obtiene información
    def obtener_info(dispositivo):
        return dispositivo.obtener_informacion()
    
    # Aplicar función a dispositivos filtrados
    sensores_temp = lambda d: isinstance(d, SensorTemperatura)
    
    print("🌡️  Activando solo sensores de temperatura:")
    resultados = sistema.aplicar_operacion_a_dispositivos(activar_dispositivo, sensores_temp)
    for resultado in resultados:
        print(f"   {resultado.get('resultado', resultado.get('error'))}")

def main():
    """Función principal que ejecuta toda la demostración"""
    mostrar_encabezado()
    
    # Crear sistema de gestión
    sistema = SistemaGestionIoT()
    print("🔧 Sistema de gestión IoT inicializado")
    
    # Crear y agregar dispositivos
    print("\n📦 Creando dispositivos de ejemplo...")
    dispositivos = crear_dispositivos_ejemplo()
    
    for dispositivo in dispositivos:
        sistema.agregar_dispositivo(dispositivo)
    
    print(f"✅ {len(dispositivos)} dispositivos agregados al sistema")
    
    # Activar algunos dispositivos aleatoriamente
    print("\n⚡ Activando dispositivos aleatoriamente...")
    dispositivos_a_activar = random.sample(dispositivos, k=6)  # Activar 6 de 9
    for dispositivo in dispositivos_a_activar:
        dispositivo.activar()
    
    # Generar algunos datos históricos
    print("\n📊 Generando datos históricos...")
    for _ in range(3):  # 3 rondas de datos
        for dispositivo in dispositivos_a_activar:
            lectura = dispositivo.generar_lectura()
            if lectura is not None:
                dispositivo.agregar_dato(lectura)
        time.sleep(0.2)
    
    # Demostraciones
    demostrar_herencia_y_polimorfismo(sistema)
    
    demostrar_encapsulacion(dispositivos[0])
    
    demostrar_funciones_builtin(sistema)
    
    demostrar_lambda_y_filter(sistema)
    
    demostrar_funcion_orden_superior(sistema)
    
    # DEMOSTRACIÓN DE FUNCIÓN RECURSIVA
    print("\n🔄 DEMOSTRACIÓN DE FUNCIÓN RECURSIVA")
    print("-" * 45)
    print("Iniciando monitoreo recursivo de 5 ciclos...")
    print("(Cada ciclo procesa todos los dispositivos activos)")
    
    resultados_monitoreo = sistema.monitorear_ciclos(5, mostrar_detalles=True)
    
    print(f"\n📈 Monitoreo completado. Total de resultados: {len(resultados_monitoreo)}")
    
    # Estadísticas finales del sistema
    print("\n📊 ESTADÍSTICAS FINALES DEL SISTEMA")
    print("-" * 40)
    resumen = sistema.obtener_resumen_sistema()
    
    print(f"📱 Total dispositivos: {resumen['estadisticas_generales']['total_dispositivos']}")
    print(f"🟢 Dispositivos activos: {resumen['estadisticas_generales']['dispositivos_activos']}")
    print(f"📊 Porcentaje activos: {resumen['estadisticas_generales']['porcentaje_activos']}%")
    
    lambda_stats = resumen['analisis_lambda']
    print(f"🌡️  Sensores temperatura: {lambda_stats['sensores_temperatura']}")
    print(f"🚶 Sensores movimiento: {lambda_stats['sensores_movimiento']}")
    print(f"📹 Cámaras: {lambda_stats['camaras']}")
    
    print("\n🎉 ¡Demostración completa del sistema IoT!")
    print("✅ Todos los requerimientos implementados:")
    print("   • Clase base abstracta con herencia")
    print("   • Uso correcto de __init__ y self")
    print("   • Encapsulación con atributos privados")
    print("   • Polimorfismo en método procesar_datos()")
    print("   • Función recursiva de monitoreo")
    print("   • Función de orden superior")
    print("   • Funciones built-in: len(), max(), min(), sum(), sorted()")
    print("   • Funciones lambda para filtrado y transformación")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Ejecución interrumpida por el usuario")
    except Exception as e:
        print(f"\n❌ Error durante la ejecución: {str(e)}")
    finally:
        print("\n🔚 Finalizando sistema...")
