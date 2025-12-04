from Material import Material

class AudioLibro (Material):
    def __init__(self, codigo:str, titulo:str, precio_base:float, duracion_min:int, narrador:str):
        super().__init__(codigo, titulo, precio_base)
        self.duracion = duracion_min
        self.narrador = narrador
        
    def calcular_costo_descarga(self):
        if self.duracion >= 120:
            self.precio_base = self.precio_base * 1.20
            return self.precio_base
        return self.precio_base
    
    def obtener_tipo(self):
        return (f"Audio libro")
    
    def mostrar_informacion(self):
        return (
            f"Codigo: {self.codigo}\n"
            f"Titulo: {self.titulo}\n"
            f"Duracion: {self.duracion} minutos\n"
            f"Narrador: {self.narrador}\n"
            f"Precio: ${self.precio_base}\n"
        )