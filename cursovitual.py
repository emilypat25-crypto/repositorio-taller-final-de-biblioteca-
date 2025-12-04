from Material import Material

class CursoVirtual(Material):
    def __init__(self, codigo:str, titulo:str, precio_base:float, categoria:str, horas:int):
        super().__init__(codigo, titulo, precio_base)
        self.categoria = categoria
        self.horas = horas
    
    def calcular_costo_descarga(self):
        if self.horas > 15:
            self.precio_base = self.precio_base * 1.25
            return self.precio_base
        return self.precio_base
    
    def obtener_tipo(self):
        return (f"Curso virtual")
    
    def mostrar_informacion(self):
        return (
            f"Codigo: {self.codigo}\n"
            f"Titulo: {self.titulo}\n"
            f"Categoria: {self.categoria}\n"
            f"Horas: {self.horas}\n"
            f"Precio: ${self.precio_base}\n"
        )