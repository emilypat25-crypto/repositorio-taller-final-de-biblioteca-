from audiolibro import AudioLibro
from cursovitual import CursoVirtual
from librodigital import LibroDigital
from revistadigital import RevistaDigital
from inventariobiblioteca import inventarioBiblioteca

def main():
    audiolibro = AudioLibro("1234","Don-quijote",100000,70,"Emily patiño")
    cursovirtual = CursoVirtual("4567","Python",200000,"Programación",20)
    librodigital = LibroDigital("8910","Opio en las nubes",150000,"Juan Pérez",350)
    revistadigital = RevistaDigital("1112","Revista quimica",50000,50,"Quimics")
    
    inventario = inventarioBiblioteca()
    inventario.agregar_recursos(audiolibro)
    inventario.agregar_recursos(cursovirtual)
    inventario.agregar_recursos(librodigital)
    inventario.agregar_recursos(revistadigital)
    inventario.listar_recursos() 
    inventario.generar_reporte()
    
if __name__ == "__main__":
    main()