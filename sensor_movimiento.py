import random
from datetime import datetime, timedelta
from dispositivo import Dispositivo

class SensorMovimiento(Dispositivo):
    """Sensor de movimiento que hereda de Dispositivo"""
    
    def __init__(self, nombre, ubicacion, id_dispositivo, sensibilidad="media"):
        super().__init__(nombre, ubicacion, id_dispositivo)
        self.__sensibilidad = sensibilidad  # Atributo privado
        self.__zona_deteccion = "Área Principal"  # Atributo privado
        self.__ultimo_movimiento = None  # Atributo privado
        self.__movimientos_consecutivos = 0  # Atributo privado
    
    @property
    def sensibilidad(self):
        return self.__sensibilidad
    
    @property
    def zona_deteccion(self):
        return self.__zona_deteccion
    
    def configurar_sensibilidad(self, nivel):
        """Configura la sensibilidad del sensor"""
        niveles_validos = ["baja", "media", "alta"]
        if nivel in niveles_validos:
            self.__sensibilidad = nivel
            print(f"Sensibilidad del sensor {self.nombre} configurada a: {nivel}")
        else:
            print(f"Nivel de sensibilidad inválido. Use: {niveles_validos}")
    
    def configurar_zona(self, zona):
        """Configura la zona de detección"""
        self.__zona_deteccion = zona
        print(f"Zona de detección configurada: {zona}")
    
    def generar_lectura(self):
        """Genera una lectura de movimiento (True/False)"""
        if self.estado == "Activo":
            # Probabilidad de detectar movimiento basada en sensibilidad
            probabilidades = {
                "baja": 0.2,
                "media": 0.4,
                "alta": 0.6
            }
            prob = probabilidades.get(self.__sensibilidad, 0.4)
            movimiento_detectado = random.random() < prob
            
            if movimiento_detectado:
                self.__ultimo_movimiento = datetime.now()
                self.__movimientos_consecutivos += 1
            else:
                self.__movimientos_consecutivos = 0
                
            return movimiento_detectado
        return None
    
    def procesar_datos(self):
        """Implementación específica para procesar datos de movimiento"""
        if self.estado != "Activo":
            return "Sensor inactivo"
        
        # Generar y agregar nueva lectura
        nueva_lectura = self.generar_lectura()
        if nueva_lectura is not None:
            self.agregar_dato(nueva_lectura)
        
        datos = self.datos_historicos
        if not datos:
            return "No hay datos para procesar"
        
        # Extraer solo los valores booleanos de movimiento
        detecciones = [dato['valor'] for dato in datos]
        
        # Análisis usando funciones built-in
        total_detecciones = sum(detecciones)  # sum() de booleanos cuenta True como 1
        total_lecturas = len(detecciones)
        porcentaje_actividad = (total_detecciones / total_lecturas) * 100
        
        # Últimas 10 lecturas para análisis de patrón reciente
        ultimas_lecturas = detecciones[-10:] if len(detecciones) >= 10 else detecciones
        actividad_reciente = sum(ultimas_lecturas)
        
        # Determinar estado de seguridad
        if self.__movimientos_consecutivos >= 3:
            estado_seguridad = "Alerta - Movimiento Sostenido"
        elif nueva_lectura:
            estado_seguridad = "Movimiento Detectado"
        elif self.__ultimo_movimiento and (datetime.now() - self.__ultimo_movimiento) < timedelta(minutes=5):
            estado_seguridad = "Actividad Reciente"
        else:
            estado_seguridad = "Zona Segura"
        
        return {
            'tipo': 'movimiento',
            'deteccion_actual': nueva_lectura,
            'estado_seguridad': estado_seguridad,
            'total_detecciones': total_detecciones,
            'porcentaje_actividad': round(porcentaje_actividad, 2),
            'actividad_reciente': actividad_reciente,
            'movimientos_consecutivos': self.__movimientos_consecutivos,
            'sensibilidad': self.__sensibilidad,
            'zona': self.__zona_deteccion,
            'ultimo_movimiento': self.__ultimo_movimiento
        }
    
    def __str__(self):
        return f"SensorMovimiento: {self.nombre} (Sensibilidad: {self.__sensibilidad}, Zona: {self.__zona_deteccion})"
