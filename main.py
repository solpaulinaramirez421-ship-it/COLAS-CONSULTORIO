from consultorio import Consultorio
from paciente import Paciente

consultorio = Consultorio()

def main():
    while True:
        print("\n--- SISTEMA DE COLAS ODONTOLOGICAS ---")
        print("1. Registrar paciente")
        print("2. Atender paciente")
        print("3. Consultar siguiente (Peek)")
        print("4. Informe de cola")
        print("5. Salir")

        opcion = input("\nDigite una opcion: ")

        if opcion == "1":
            p = Paciente()
            p.nombre = input("Nombre: ")
            p.fecha_cita = input("Fecha (AAAA-MM-DD): ")
            p.procedimiento = input("Procedimiento: ")
            p.prioridad = input("Prioridad: ")
            p.monto_transaccion = float(input("Costo: "))
            consultorio.encolar_paciente(p)
        
        elif opcion == "2":
            consultorio.atender_siguiente()

        elif opcion == "3":
            consultorio.consultar_quien_sigue()

        elif opcion == "4":
            consultorio.generar_informe()

        elif opcion == "5":
            print("Saliendo...")
            break

if __name__ == "__main__":
    main()