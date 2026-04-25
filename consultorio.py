from collections import deque
from paciente import Paciente

class Consultorio:
    def __init__(self):
        self.cola_de_contingencia = deque()

    def encolar_paciente(self, paciente: Paciente):
        
        if paciente.procedimiento.lower() == "extraccion" and paciente.prioridad.lower() == "urgente":
            self.cola_de_contingencia.append(paciente)
            lista_temp = list(self.cola_de_contingencia)
            lista_temp.sort(key=lambda x: x.fecha_cita)
            self.cola_de_contingencia = deque(lista_temp)
            print(f"\n[SISTEMA] {paciente.nombre} registrado con exito.")
        else:
            print(f"\n[!] No cumple criterios de urgencia (Extraccion/Urgente).")

    def atender_siguiente(self):
        if len(self.cola_de_contingencia) > 0:
            p = self.cola_de_contingencia.popleft()
            print(f"\n[ATENDIENDO] {p.nombre}")
        else:
            print("\n[!] No hay pacientes en cola.")

    def consultar_quien_sigue(self):
        if len(self.cola_de_contingencia) > 0:
            print(f"\n[SIGUIENTE] El proximo es: {self.cola_de_contingencia[0].nombre}")
        else:
            print("\n[!] La cola esta vacia.")

    def generar_informe(self):
        print("\n--- INFORME DE COLA ---")
        if not self.cola_de_contingencia:
            print("Cola vacia.")
        else:
            for i, p in enumerate(self.cola_de_contingencia):
                print(f"{i+1}. {p.nombre} | Fecha: {p.fecha_cita}")