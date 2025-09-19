import random
import time
from datetime import datetime
from dispositivo import Dispositivo
from sensor_temperatura import SensorTemperatura
from sensor_movimiento import SensorMovimiento
from camara import Camara

class SistemaGestionIoT:
    """Sistema principal para gestionar dispositivos IoT"""
    
    def __init__(self):
        self.__dispositivos = []  # Lista privada de dispositivos
        self.__ciclos_monitoreo = 0  # Contador privado
        self.__alertas = []  # Lista privada de alertas
    
    @property
    def dispositivos(self):
        return self.__dispositivos.copy()
    
    @property
    def total_dispositivos(self):
        return len(self.__dispositivos)
    
    def agregar_dispositivo(self, dispositivo):
        """Agrega un dispositivo al sistema"""
        if isinstance(dispositivo, Dispositivo):
            self.__dispositivos.append(dispositivo)
            print(f"Dispositivo {dispositivo.nombre} agregado al sistema")
            return True
        else:
            print("Error: Solo se pueden agregar objetos tipo Dispositivo")
            return False
    
    def remover_dispositivo(self, id_dispositivo):
        """Remueve un dispositivo por ID"""
        dispositivo = self.__buscar_dispositivo(id_dispositivo)
        if dispositivo:
            self.__dispositivos.remove(dispositivo)
            print(f"Dispositivo {dispositivo.nombre} removido del sistema")
            return True
        else:
            print(f"Dispositivo con ID {id_dispositivo} no encontrado")
            return False
    
    def __buscar_dispositivo(self, id_dispositivo):
        """Método privado para buscar dispositivo por ID"""
        for dispositivo in self.__dispositivos:
            if dispositivo.id_dispositivo == id_dispositivo:
                return dispositivo
        return None
    
    # FUNCIÓN RECURSIVA - Requerimiento específico
    def monitorear_ciclos(self, ciclos_restantes, mostrar_detalles=True):
        """
        Función recursiva que monitorea ciclos reduciéndolos hasta llegar a 0
        Cada ciclo procesa todos los dispositivos activos
        """
        if ciclos_restantes <= 0:
            print("🔄 Monitoreo completado - Todos los ciclos han terminado")
            return []
        
        print(f"\n{'='*50}")
        print(f"🔄 CICLO DE MONITOREO #{ciclos_restantes}")
        print(f"{'='*50}")
        
        # Procesar todos los dispositivos en este ciclo
        resultados_ciclo = []
        dispositivos_activos = list(filter(lambda d: d.estado == "Activo", self.__dispositivos))
        
        if not dispositivos_activos:
            print("⚠️  No hay dispositivos activos para monitorear")
        else:
            for dispositivo in dispositivos_activos:
                try:
                    resultado = dispositivo.procesar_datos()
                    resultados_ciclo.append({
                        'dispositivo': dispositivo.nombre,
                        'tipo': type(dispositivo).__name__,
                        'resultado': resultado,
                        'ciclo': ciclos_restantes
                    })
                    
                    if mostrar_detalles:
                        print(f"📊 {dispositivo.nombre}: {self.__formatear_resultado_breve(resultado)}")
                        
                except Exception as e:
                    print(f"❌ Error procesando {dispositivo.nombre}: {str(e)}")
        
        # Pequeña pausa para simular tiempo real
        time.sleep(0.5)
        
        # LLAMADA RECURSIVA - Reducir ciclos en 1 y continuar
        resultados_siguientes = self.monitorear_ciclos(ciclos_restantes - 1, mostrar_detalles)
        
        # Combinar resultados del ciclo actual con los siguientes
        return resultados_ciclo + resultados_siguientes
    
    def __formatear_resultado_breve(self, resultado):
        """Método privado para formatear resultados de manera breve"""
        if isinstance(resultado, dict):
            tipo = resultado.get('tipo', 'desconocido')
            if tipo == 'temperatura':
                return f"Temp: {resultado.get('lectura_actual', 'N/A')} ({resultado.get('estado', 'N/A')})"
            elif tipo == 'movimiento':
                return f"Movimiento: {'Sí' if resultado.get('deteccion_actual') else 'No'} ({resultado.get('estado_seguridad', 'N/A')})"
            elif tipo == 'camara':
                return f"Calidad: {resultado.get('calidad_actual', 'N/A')}% ({resultado.get('estado_camara', 'N/A')})"
        return str(resultado)[:50] + "..." if len(str(resultado)) > 50 else str(resultado)
    
    # FUNCIÓN QUE RECIBE OTRA FUNCIÓN COMO PARÁMETRO - Requerimiento específico
    def aplicar_operacion_a_dispositivos(self, operacion_func, filtro_func=None):
        """
        Aplica una función a todos los dispositivos (o a los filtrados)
        operacion_func: función que se aplica a cada dispositivo
        filtro_func: función opcional para filtrar dispositivos
        """
        dispositivos_objetivo = self.__dispositivos
        
        if filtro_func:
            dispositivos_objetivo = list(filter(filtro_func, self.__dispositivos))
        
        resultados = []
        for dispositivo in dispositivos_objetivo:
            try:
                resultado = operacion_func(dispositivo)
                resultados.append({
                    'dispositivo': dispositivo.nombre,
                    'resultado': resultado
                })
            except Exception as e:
                resultados.append({
                    'dispositivo': dispositivo.nombre,
                    'error': str(e)
                })
        
        return resultados
    
    # USO DE FUNCIONES BUILT-IN: len(), max(), min(), sum(), sorted()
    def generar_estadisticas_sistema(self):
        """Genera estadísticas del sistema usando funciones built-in"""
        if not self.__dispositivos:
            return "No hay dispositivos en el sistema"
        
        # Usar len() para contar
        total_dispositivos = len(self.__dispositivos)
        dispositivos_activos = len([d for d in self.__dispositivos if d.estado == "Activo"])
        
        # Recopilar datos históricos de todos los dispositivos
        todos_los_datos = []
        for dispositivo in self.__dispositivos:
            todos_los_datos.extend(dispositivo.datos_historicos)
        
        if not todos_los_datos:
            datos_estadisticas = "No hay datos históricos"
        else:
            # Usar len() para total de registros
            total_registros = len(todos_los_datos)
            
            # Extraer timestamps y usar max(), min()
            timestamps = [dato['timestamp'] for dato in todos_los_datos]
            primer_registro = min(timestamps)
            ultimo_registro = max(timestamps)
            
            # Contar registros por dispositivo
            registros_por_dispositivo = {}
            for dato in todos_los_datos:
                dispositivo_id = dato['dispositivo_id']
                registros_por_dispositivo[dispositivo_id] = registros_por_dispositivo.get(dispositivo_id, 0) + 1
            
            # Usar max(), min() en los conteos
            max_registros = max(registros_por_dispositivo.values()) if registros_por_dispositivo else 0
            min_registros = min(registros_por_dispositivo.values()) if registros_por_dispositivo else 0
            
            # Usar sorted() para ordenar dispositivos por cantidad de registros
            dispositivos_ordenados = sorted(
                registros_por_dispositivo.items(), 
                key=lambda x: x[1], 
                reverse=True
            )
            
            datos_estadisticas = {
                'total_registros': total_registros,
                'primer_registro': primer_registro,
                'ultimo_registro': ultimo_registro,
                'max_registros_dispositivo': max_registros,
                'min_registros_dispositivo': min_registros,
                'dispositivos_por_actividad': dispositivos_ordenados
            }
        
        return {
            'total_dispositivos': total_dispositivos,
            'dispositivos_activos': dispositivos_activos,
            'dispositivos_inactivos': total_dispositivos - dispositivos_activos,
            'porcentaje_activos': round((dispositivos_activos / total_dispositivos) * 100, 2),
            'datos_historicos': datos_estadisticas
        }
    
    # USO DE FUNCIÓN LAMBDA - Requerimiento específico
    def filtrar_dispositivos_con_lambda(self):
        """Usa funciones lambda para filtrar y transformar datos de dispositivos"""
        
        # Lambda para filtrar dispositivos activos
        dispositivos_activos = list(filter(lambda d: d.estado == "Activo", self.__dispositivos))
        
        # Lambda para filtrar por tipo de dispositivo
        sensores_temperatura = list(filter(lambda d: isinstance(d, SensorTemperatura), self.__dispositivos))
        sensores_movimiento = list(filter(lambda d: isinstance(d, SensorMovimiento), self.__dispositivos))
        camaras = list(filter(lambda d: isinstance(d, Camara), self.__dispositivos))
        
        # Lambda para transformar dispositivos a información básica
        info_dispositivos = list(map(lambda d: {
            'nombre': d.nombre,
            'tipo': type(d).__name__,
            'estado': d.estado,
            'ubicacion': d.ubicacion,
            'total_datos': len(d.datos_historicos)
        }, self.__dispositivos))
        
        # Lambda para ordenar dispositivos por nombre
        dispositivos_ordenados = sorted(self.__dispositivos, key=lambda d: d.nombre)
        
        # Lambda para filtrar dispositivos con datos
        dispositivos_con_datos = list(filter(lambda d: len(d.datos_historicos) > 0, self.__dispositivos))
        
        # Lambda para calcular promedios (ejemplo con sensores de temperatura)
        if sensores_temperatura:
            temperaturas_promedio = list(map(
                lambda sensor: {
                    'sensor': sensor.nombre,
                    'promedio': sum([dato['valor'] for dato in sensor.datos_historicos]) / len(sensor.datos_historicos) 
                    if sensor.datos_historicos else 0
                },
                sensores_temperatura
            ))
        else:
            temperaturas_promedio = []
        
        return {
            'total_dispositivos': len(self.__dispositivos),
            'dispositivos_activos': len(dispositivos_activos),
            'sensores_temperatura': len(sensores_temperatura),
            'sensores_movimiento': len(sensores_movimiento),
            'camaras': len(camaras),
            'dispositivos_con_datos': len(dispositivos_con_datos),
            'info_completa': info_dispositivos,
            'dispositivos_ordenados': [d.nombre for d in dispositivos_ordenados],
            'temperaturas_promedio': temperaturas_promedio
        }
    
    def activar_todos_dispositivos(self):
        """Activa todos los dispositivos del sistema"""
        return self.aplicar_operacion_a_dispositivos(lambda d: d.activar())
    
    def desactivar_todos_dispositivos(self):
        """Desactiva todos los dispositivos del sistema"""
        return self.aplicar_operacion_a_dispositivos(lambda d: d.desactivar())
    
    def obtener_resumen_sistema(self):
        """Obtiene un resumen completo del sistema"""
        estadisticas = self.generar_estadisticas_sistema()
        filtros_lambda = self.filtrar_dispositivos_con_lambda()
        
        return {
            'timestamp': datetime.now(),
            'estadisticas_generales': estadisticas,
            'analisis_lambda': filtros_lambda,
            'dispositivos': [d.obtener_informacion() for d in self.__dispositivos]
        }
    
    def __str__(self):
        return f"SistemaGestionIoT: {len(self.__dispositivos)} dispositivos registrados"
