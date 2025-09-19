import random
from datetime import datetime
from abc import ABC, abstractmethod

class Dispositivo(ABC):
    """Clase base abstracta para todos los dispositivos IoT""" 
    
    def __init__(self, nombre, ubicacion, id_dispositivo):
        self.nombre = nombre
        self.ubicacion = ubicacion
        self.id_dispositivo = id_dispositivo
        self.__estado = "Inactivo"  # Atributo privado
        self.__datos_historicos = []  # Atributo privado
        self._timestamp_ultimo_dato = None  # Atributo protegido
    
    # Métodos getter
    def get_nombre(self):
        return self.nombre
    
    @property
    def ubicacion(self):
        return self.ubicacion
    
    @property
    def id_dispositivo(self):
        return self.id_dispositivo            
    
    @property
    def estado(self):
        return self.__estado
    
    @property
    def datos_historicos(self):
        return self.__datos_historicos.copy()  # Retorna copia para proteger datos
    
    # Métodos privados (Abstracción)
    def __actualizar_timestamp(self):
        """Método privado para actualizar timestamp"""
        self._timestamp_ultimo_dato = datetime.now()
    
    def __validar_dato(self, dato):
        """Método privado para validar datos"""
        return dato is not None and isinstance(dato, (int, float, str, bool))
    
    # Métodos públicos
    def activar(self):
        """Activa el dispositivo"""
        self.__estado = "Activo"
        print(f"Dispositivo {self.nombre} activado")
    
    def desactivar(self):
        """Desactiva el dispositivo"""
        self.__estado = "Inactivo"
        print(f"Dispositivo {self.nombre} desactivado")
    
    def agregar_dato(self, dato):
        """Agrega un dato al historial si es válido"""
        if self.__validar_dato(dato):
            self.__datos_historicos.append({
                'valor': dato,
                'timestamp': datetime.now(),
                'dispositivo_id': self.id_dispositivo            
            })
            self.__actualizar_timestamp()
            return True
        return False
    
    def obtener_informacion(self):
        """Retorna información básica del dispositivo"""
        return {
            'nombre': self.nombre,
            'ubicacion': self.ubicacion,
            'id': self.id_dispositivo            ,
            'estado': self.__estado,
            'total_datos': len(self.__datos_historicos),
            'ultimo_dato': self._timestamp_ultimo_dato
        }
    
    # Método abstracto que debe ser implementado por subclases (Polimorfismo)
    @abstractmethod
    def procesar_datos(self):
        #Método abstracto, debe ser implementado por cada subclase
        pass
    
    @abstractmethod
    def generar_lectura(self):
        #Método abstracto, debe ser implementado por cada subclase
        pass