Sistema de Notificaciones para Clínica (Factory Method + Observer)
Este proyecto demuestra cómo pueden trabajar juntos los patrones Factory Method y Observer para crear un sistema de notificaciones automáticas en una clínica. Los médicos y pacientes reciben avisos (citas nuevas, resultados, alarmas) según su rol.

Patrones aplicados
Observer: Permite que múltiples observadores (médicos y pacientes) reciban notificaciones automáticamente siempre que el sistema clínico registre un evento relevante.

Factory Method: Facilita la creación de diferentes tipos de notificación (Email, SMS) sin necesidad de modificar el código principal; solo se añaden nuevas clases y fábricas.

Archivos principales
main.py: Incluye la implementación de los patrones y el ejemplo de uso.

README.md: Esta documentación.

Uso básico
text
python main.py
Ejemplo de salida
text
Dr. Ana Torres recibe notificación: Nueva cita agendada para mañana a las 9 AM
Paciente Mario Ramos recibe notificación: Nueva cita agendada para mañana a las 9 AM
[EMAIL] Enviando correo: Nueva cita agendada para mañana a las 9 AM

Dr. Ana Torres recibe notificación: Resultados de laboratorio listos
Paciente Mario Ramos recibe notificación: Resultados de laboratorio listos
[SMS] Enviando SMS: Resultados de laboratorio listos