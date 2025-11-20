# Definición de la clase Observador (interface abstracta)
class Observador:
    def actualizar(self, mensaje):
        # Este método debe ser implementado por las subclases
        pass

# Observadores concretos
class Medico(Observador):
    def __init__(self, nombre):
        self.nombre = nombre

    def actualizar(self, mensaje):
        print(f"Dr. {self.nombre} recibe notificación: {mensaje}")

class Paciente(Observador):
    def __init__(self, nombre):
        self.nombre = nombre

    def actualizar(self, mensaje):
        print(f"Paciente {self.nombre} recibe notificación: {mensaje}")

# Sujeto/Observable (el sistema que notifica cambios)
class Clinica:
    def __init__(self):
        self.observadores = []

    def agregar(self, observador):
        self.observadores.append(observador)

    def eliminar(self, observador):
        self.observadores.remove(observador)

    def notificar(self, mensaje):
        for obs in self.observadores:
            obs.actualizar(mensaje)

# Uso del patrón Observer
if __name__ == "__main__":
    clinica = Clinica()
    dr_ana = Medico("Ana Torres")
    paciente_mario = Paciente("Mario Ramos")
    clinica.agregar(dr_ana)
    clinica.agregar(paciente_mario)

    clinica.notificar("Nueva cita agendada para mañana a las 9 AM")
    clinica.notificar("Resultados de laboratorio listos")
