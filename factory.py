from abc import ABC, abstractmethod

# Observer
class Observador(ABC):
    @abstractmethod
    def actualizar(self, mensaje):
        pass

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

# Sujeto que gestiona las notificaciones
class Clinica:
    def __init__(self):
        self.observadores = []
        self.estado = None

    def agregar(self, observador):
        self.observadores.append(observador)

    def eliminar(self, observador):
        self.observadores.remove(observador)

    def notificar(self, mensaje, tipo_notif):
        notificacion = NotificacionFactory.crear(tipo_notif)
        notificacion.enviar(mensaje)
        for obs in self.observadores:
            obs.actualizar(mensaje)

    def cambiar_estado(self, nuevo_estado, tipo_notif):
        self.estado = nuevo_estado
        print(f"Estado clínico actualizado: {nuevo_estado}")
        self.notificar(nuevo_estado, tipo_notif)

# Factory Method y sus productos
class Notificacion(ABC):
    @abstractmethod
    def enviar(self, mensaje):
        pass

class Email(Notificacion):
    def enviar(self, mensaje):
        print(f"[EMAIL] Enviando correo: {mensaje}")

class SMS(Notificacion):
    def enviar(self, mensaje):
        print(f"[SMS] Enviando SMS: {mensaje}")

class NotificacionFactory:
    @staticmethod
    def crear(tipo):
        if tipo == "email":
            return Email()
        elif tipo == "sms":
            return SMS()
        else:
            raise ValueError("Tipo de notificación no soportado")

# Prueba de uso

if __name__ == "__main__":
    clinica = Clinica()
    dr_ana = Medico("Ana Torres")
    paciente_mario = Paciente("Mario Ramos")
    clinica.agregar(dr_ana)
    clinica.agregar(paciente_mario)

    clinica.cambiar_estado("Nueva cita asignada a Mario", "email")
    clinica.cambiar_estado("Resultado de laboratorio listo", "sms")
