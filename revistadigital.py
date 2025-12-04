from Material import Material

class RevistaDigital (Material):
    def __init__(self, codigo:str, titulo:str, precio_base:float, edicion:int, tema:str):
        super().__init__(codigo, titulo, precio_base)
        self.edicion = edicion
        self.tema = tema
    
    def calcular_costo_descarga(self):
        if self.tema in ["cientifico"]:
            self.precio_base = self.precio_base * 1.15
            return self.precio_base
        return self.precio_base
    
    def obtener_tipo(self):
        return (f"Libro digital")
    
    def mostrar_informacion(self):
        return (
            f"Codigo: {self.codigo}\n"
            f"Titulo: {self.titulo}\n"
            f"Edicion: {self.edicion}\n"
            f"Tema: {self.tema}\n"
            f"Precio: ${self.precio_base}\n"
        )