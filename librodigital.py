from Material import Material

class LibroDigital(Material):
    def __init__(self, codigo:str, titulo:str, precio_base:float, autor:str, num_paginas:int):
        super().__init__(codigo, titulo, precio_base)
        self.autor = autor
        self.num_paginas = num_paginas
    
    def calcular_costo_descarga(self):
        if self.num_paginas >= 300:
            self.precio_base = self.precio_base * 1.10
            return self.precio_base
        return self.precio_base
    
    def obtener_tipo(self):
        return (f"Libro digital")
    
    def mostrar_informacion(self):
        return (
            f"Codigo: {self.codigo}\n"
            f"Titulo: {self.titulo}\n"
            f"Autor: {self.autor}\n"
            f"Numero de paginas: {self.num_paginas}\n"
            f"Precio: ${self.precio_base}\n"
        )