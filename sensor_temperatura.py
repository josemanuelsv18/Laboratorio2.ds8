import random
from dispositivo import Dispositivo

class SensorTemperatura(Dispositivo):
    """Sensor de temperatura que hereda de Dispositivo"""
    
    def __init__(self, nombre, ubicacion, id_dispositivo, rango_min=-10, rango_max=50):
        super().__init__(nombre, ubicacion, id_dispositivo)
        self.__rango_min = rango_min  # Atributo privado específico
        self.__rango_max = rango_max  # Atributo privado específico
        self.__unidad = "°C"  # Atributo privado
        self.__calibracion = 0.0  # Atributo privado para calibración
    
    @property
    def rango_min(self):
        return self.__rango_min
    
    @property
    def rango_max(self):
        return self.__rango_max
    
    @property
    def unidad(self):
        return self.__unidad
    
    def calibrar(self, offset):
        """Calibra el sensor con un offset"""
        self.__calibracion = offset
        print(f"Sensor {self.nombre} calibrado con offset: {offset}°C")
    
    def generar_lectura(self):
        """Genera una lectura de temperatura aleatoria"""
        if self.estado == "Activo":
            temperatura_base = random.uniform(self.__rango_min, self.__rango_max)
            temperatura_calibrada = temperatura_base + self.__calibracion
            return round(temperatura_calibrada, 2)
        return None
    
    def procesar_datos(self):
        """Implementación específica para procesar datos de temperatura"""
        if self.estado != "Activo":
            return "Sensor inactivo"
        
        # Generar y agregar nueva lectura
        nueva_lectura = self.generar_lectura()
        if nueva_lectura is not None:
            self.agregar_dato(nueva_lectura)
        
        datos = self.datos_historicos
        if not datos:
            return "No hay datos para procesar"
        
        # Extraer solo los valores de temperatura
        temperaturas = [dato['valor'] for dato in datos]
        
        # Análisis de datos usando funciones built-in
        temperatura_actual = temperaturas[-1]
        temperatura_promedio = sum(temperaturas) / len(temperaturas)
        temperatura_min = min(temperaturas)
        temperatura_max = max(temperaturas)
        
        # Clasificar temperatura actual
        if temperatura_actual < 10:
            estado_temp = "Frío"
        elif temperatura_actual > 30:
            estado_temp = "Caliente"
        else:
            estado_temp = "Normal"
        
        return {
            'tipo': 'temperatura',
            'lectura_actual': f"{temperatura_actual}{self.__unidad}",
            'estado': estado_temp,
            'promedio': f"{round(temperatura_promedio, 2)}{self.__unidad}",
            'minima': f"{temperatura_min}{self.__unidad}",
            'maxima': f"{temperatura_max}{self.__unidad}",
            'total_lecturas': len(temperaturas),
            'alerta': temperatura_actual < 0 or temperatura_actual > 40
        }
    
    def __str__(self):
        return f"SensorTemperatura: {self.nombre} (Rango: {self.__rango_min}-{self.__rango_max}{self.__unidad})"
