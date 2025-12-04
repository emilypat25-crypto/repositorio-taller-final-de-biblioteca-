from Recurodigitalabs import RecursoDigital

class Material(RecursoDigital):
    def __init__(self, codigo:str, titulo:str, precio_base:float):
        self.validacion_codigo(codigo)
        self.validacion_precios(precio_base)
        self.codigo = codigo
        self.titulo = titulo
        self.precio_base = precio_base
        
    @staticmethod
    def validacion_codigo(codigo):
        try:
            if not codigo: raise ValueError
        except (ValueError,TypeError):
            return "El codigo no puede estar vacio"
    
    @staticmethod
    def validacion_precios(precio):
        try:
            if precio <= 0: raise ValueError
        except (ValueError,TypeError):
            return "El precio no puede ser menor o igual a cero"
        
    # metodo magico
    def __str__(self):
        return f"{self.codigo}-{self.titulo} (${self.precio_base})"
    