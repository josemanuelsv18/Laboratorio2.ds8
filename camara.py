import random
from datetime import datetime
from dispositivo import Dispositivo

class Camara(Dispositivo):
    """Cámara de seguridad que hereda de Dispositivo"""
    
    def __init__(self, nombre, ubicacion, id_dispositivo, resolution="1080p", tiene_vision_nocturna=True):
        super().__init__(nombre, ubicacion, id_dispositivo)
        self.__resolution = resolution  # Atributo privado
        self.__tiene_vision_nocturna = tiene_vision_nocturna  # Atributo privado
        self.__angulo_vision = 90  # Atributo privado (grados)
        self.__imagenes_capturadas = 0  # Atributo privado
        self.__calidad_imagen = "Normal"  # Atributo privado
        self.__modo_grabacion = "Continua"  # Atributo privado
    
    @property
    def resolution(self):
        return self.__resolution
    
    @property
    def tiene_vision_nocturna(self):
        return self.__tiene_vision_nocturna
    
    @property
    def angulo_vision(self):
        return self.__angulo_vision
    
    @property
    def imagenes_capturadas(self):
        return self.__imagenes_capturadas
    
    def configurar_calidad(self, calidad):
        """Configura la calidad de imagen"""
        calidades_validas = ["Baja", "Normal", "Alta", "Ultra"]
        if calidad in calidades_validas:
            self.__calidad_imagen = calidad
            print(f"Calidad de imagen configurada a: {calidad}")
        else:
            print(f"Calidad inválida. Use: {calidades_validas}")
    
    def cambiar_modo_grabacion(self, modo):
        """Cambia el modo de grabación"""
        modos_validos = ["Continua", "Por Movimiento", "Programada"]
        if modo in modos_validos:
            self.__modo_grabacion = modo
            print(f"Modo de grabación cambiado a: {modo}")
        else:
            print(f"Modo inválido. Use: {modos_validos}")
    
    def ajustar_angulo(self, angulo):
        """Ajusta el ángulo de visión"""
        if 0 <= angulo <= 180:
            self.__angulo_vision = angulo
            print(f"Ángulo de visión ajustado a: {angulo}°")
        else:
            print("Ángulo debe estar entre 0 y 180 grados")
    
    def generar_lectura(self):
        """Genera datos de captura de imagen/video"""
        if self.estado == "Activo":
            # Simular captura de imagen con diferentes métricas
            self.__imagenes_capturadas += 1
            
            # Simular datos de calidad de imagen y detección
            calidad_base = {"Baja": 60, "Normal": 75, "Alta": 85, "Ultra": 95}
            calidad_score = calidad_base[self.__calidad_imagen] + random.randint(-10, 10)
            
            # Simular detección de objetos/personas
            objetos_detectados = random.randint(0, 5)
            personas_detectadas = random.randint(0, 3)
            
            # Simular condiciones de iluminación
            es_dia = datetime.now().hour >= 6 and datetime.now().hour <= 18
            if not es_dia and not self.__tiene_vision_nocturna:
                calidad_score = max(calidad_score - 20, 20)
            
            captura_data = {
                'timestamp': datetime.now(),
                'calidad_score': max(0, min(100, calidad_score)),
                'objetos_detectados': objetos_detectados,
                'personas_detectadas': personas_detectadas,
                'es_dia': es_dia,
                'resolution': self.__resolution,
                'numero_imagen': self.__imagenes_capturadas
            }
            
            return captura_data
        return None
    
    def procesar_datos(self):
        """Implementación específica para procesar datos de cámara"""
        if self.estado != "Activo":
            return "Cámara inactiva"
        
        # Generar y agregar nueva captura
        nueva_captura = self.generar_lectura()
        if nueva_captura is not None:
            self.agregar_dato(nueva_captura)
        
        datos = self.datos_historicos
        if not datos:
            return "No hay capturas para procesar"
        
        # Extraer datos para análisis
        capturas = [dato['valor'] for dato in datos]
        
        # Análisis usando funciones built-in
        calidades = [captura['calidad_score'] for captura in capturas]
        objetos_totales = [captura['objetos_detectados'] for captura in capturas]
        personas_totales = [captura['personas_detectadas'] for captura in capturas]
        
        calidad_promedio = sum(calidades) / len(calidades)
        calidad_minima = min(calidades)
        calidad_maxima = max(calidades)
        
        total_objetos = sum(objetos_totales)
        total_personas = sum(personas_totales)
        
        # Análisis de actividad
        capturas_con_actividad = len([c for c in capturas if c['objetos_detectados'] > 0 or c['personas_detectadas'] > 0])
        porcentaje_actividad = (capturas_con_actividad / len(capturas)) * 100
        
        # Estado de la cámara basado en última captura
        ultima_captura = capturas[-1]
        if ultima_captura['calidad_score'] < 40:
            estado_camara = "Calidad Deficiente"
        elif ultima_captura['personas_detectadas'] > 0:
            estado_camara = "Personas Detectadas"
        elif ultima_captura['objetos_detectados'] > 2:
            estado_camara = "Alta Actividad"
        else:
            estado_camara = "Vigilancia Normal"
        
        return {
            'tipo': 'camara',
            'estado_camara': estado_camara,
            'calidad_actual': ultima_captura['calidad_score'],
            'calidad_promedio': round(calidad_promedio, 2),
            'calidad_minima': calidad_minima,
            'calidad_maxima': calidad_maxima,
            'total_capturas': len(capturas),
            'total_objetos_detectados': total_objetos,
            'total_personas_detectadas': total_personas,
            'porcentaje_actividad': round(porcentaje_actividad, 2),
            'resolution': self.__resolution,
            'modo_grabacion': self.__modo_grabacion,
            'vision_nocturna': self.__tiene_vision_nocturna,
            'angulo_vision': self.__angulo_vision,
            'ultima_deteccion': {
                'objetos': ultima_captura['objetos_detectados'],
                'personas': ultima_captura['personas_detectadas'],
                'es_dia': ultima_captura['es_dia']
            }
        }
    
    def __str__(self):
        return f"Camara: {self.nombre} ({self.__resolution}, Vision Nocturna: {self.__tiene_vision_nocturna})"
