from Material import Material

class inventarioBiblioteca:
    def __init__(self):
        self.lista = []
        
    def agregar_recursos(self,recurso):
        try:
            if not recurso:
                raise ValueError
            self.lista.append(recurso)
        except:
            print("Debes de ingresar un recursos para agregarlo")
            
    def listar_recursos(self):
        try:
            for i in self.lista:
                print(i.mostrar_informacion())
        except:
            print("No se lograron listar los recursos")
    
    def __len__(self):
        return len(self.lista)
    
    def __getitem__(self, index):
        return self._lista[index]
    
    def generar_reporte(self):
        print("------------Reporte--------------")
        total_final = 0
        for i in self.lista:
            print("\n",i.obtener_tipo())
            print(" ",i.titulo)
            print(" ",i.calcular_costo_descarga())
            total_final += i.calcular_costo_descarga()
        
        print(f"--------Costo final recursos-------\n {total_final}")        