He leído la política de uso de IA de la asignatura.

# Declaración de uso de IA · Lab 2 · E059

<!--
Si usáis IA: borrad la línea «No he usado IA.» y copiad el bloque de abajo una vez por cada uso,
numerando las entradas (## Entrada 1, ## Entrada 2…). La entrada de ejemplo sin tocar no cuenta.
Los siete campos son obligatorios; si fue solo como tutor o para la ortografía, escribid
«no aplica» en «Código recibido» y en «Evidencia de ejecución».

## Entrada 1

- **Herramienta: Copilot**
- **Prompt (literal, copiado tal cual): Actúa como revisor senior de código Python. Revisa este archivo como si fuera un Pull Request.
Para cada problema indica: línea, principio o regla que incumple, gravedad (alta, media, baja)
y una propuesta concreta de cambio. Incluye diseño (SOLID), seguridad, pruebas y estilo.**
- **Código recibido (el fragmento, o la ruta del archivo donde está): He identificado riesgos verificables en concurrencia, diseño y exposición de datos; ahora cierro la revisión con numeración exacta y pruebas faltantes.

Revisión de Pull Request
Línea	Problema / principio incumplido	Gravedad	Propuesta concreta
servicio_citas.py:88	DRY / divergencia de configuración: la duración se duplica fuera de DURACIONES. Si se modifica el diccionario, este cálculo seguirá usando 45/30.	Media	Usar fin = inicio + timedelta(minutes=DURACIONES[esp]).
servicio_citas.py:93	Solapamientos no detectados / integridad de datos: solo se comprueba que no exista una cita con el mismo inicio. Una cita a las 10:00 puede solaparse con otra a las 10:30.	Alta	Consultar: inicio_cita < fin_nueva AND fin_cita > inicio_nuevo; además añadir una restricción o bloqueos a nivel de base de datos.
servicio_citas.py:93	Condición de carrera: dos solicitudes pueden seleccionar el mismo profesional antes de insertar.	Alta	Utilizar transacción serializable o bloqueo por profesional (SELECT ... FOR UPDATE) y una restricción única/constraint que impida solapamientos.
servicio_citas.py:40	Migraciones incompletas: CREATE TABLE IF NOT EXISTS no modifica esquemas existentes, por lo que restricciones e índices no aparecerán en bases ya creadas.	Media	Incorporar migraciones versionadas para índices y restricciones, en vez de crear la estructura dentro del constructor.
servicio_citas.py:121	Consistencia de reserva/SMS: la cita se confirma en base de datos y el correo se envía después. Si SMTP falla, se devuelve 500 aunque la cita ya exista.	Alta	Persistir primero un evento de notificación, enviarlo mediante worker/outbox y hacerlo reinteligible e idempotente.
servicio_citas.py:131	Gestión de recursos: si send_message() falla, quit() no se ejecuta y la conexión puede quedar abierta.	Media	Usar with smtplib.SMTP(...) as smtp: y manejar las excepciones concretas.
servicio_citas.py:143	Cancelaciones concurrentes: el estado se verifica y después se actualiza sin bloqueo ni condición estado='activa'; dos operaciones pueden completar simultáneamente.	Alta	Bloquear la fila con FOR UPDATE o actualizar únicamente con WHERE estado='activa' y comprobar rowcount.
servicio_citas.py:163	La cancelación no es reversible ante fallo externo: igual que la reserva, la operación puede quedar cancelada sin que el paciente reciba el aviso.	Media	Usar outbox/transacción compartida o notificación asíncrona con reintentos.
main.py:34	Control de acceso ausente: cualquier cliente puede cancelar una cita por su ID. Incumple autorización y protección de IDOR.	Alta	Exigir autenticación y comprobar que el usuario autorizado puede cancelar esa cita. Registrar intentos rechazados.
main.py:40	Exposición de datos personales: el historial devuelve teléfono, especialista y citas sin autenticación ni autorización.	Alta	Proteger el endpoint, evitar que el número de teléfono sea un identificador en la URL y limitar/filtrar datos.
servicio_citas.py:31	Secretos y configuración inseguros: se incluye una contraseña PostgreSQL predeterminada en código.	Media	Eliminar credenciales predeterminadas y exigir variables de entorno validadas al arrancar.
servicio_citas.py:77	Fechas incorrectas o inconsistentes: datetime.now()/TIMESTAMP son ingenuos; una fecha ISO con zona horaria puede provocar TypeError o almacenar horas incorrectas.	Media	Rechazar zonas horarias o normalizar a UTC; usar tipos timezone-aware y una única fuente de tiempo.
servicio_citas.py:73	Validación insuficiente del teléfono: ++34600111222 se acepta y después se almacena de forma distinta a +34600111222.	Media	Normalizar exactamente una vez al formato E.164 o un patrón definido, con Pydantic. Mantener el mismo formato en historial y cancelación.
servicio_citas.py:29	SRP/DIP: ServicioCitas mezcla configuración, esquema de SQL, reglas de negocio, asignación de profesionales y SMTP.	Media	Separar repositorio SQL, asignador de profesionales, servicio de citas y servicio/notificador de mensajes; inyectar dependencias.
servicio_citas.py:67	Seguridad de tipos y estilo: métodos sin tipos, parámetros genéricos y parámetros largos dificultan detectar incompatibilidades.	Baja	Añadir tipos (Mapping, dataclass/Pydantic, datetime, int, list[...]) y mantener ruff format.
Pruebas recomendadas
Debe añadirse una prueba concurrente de dos reservas al mismo profesional y solapamiento.
Debe añadirse una prueba de SMTP caído para verificar que no queda una reserva parcial o que el aviso queda fuera de banda.
Deben probarse doble cancelación concurrente y cancelación por dos procesos.
Deben añadirse pruebas de zona horaria, teléfono inválido/normalización y parámetros de cita inválidos.
Deben existir pruebas de autorización para reserva/cancelación/historial.
Faltan también pruebas de solapamiento en test_reservar.py, no solo citas en el mismo minuto inicial.
Verificación
No pude ejecutar las pruebas porque el entorno local no tiene disponible el daemon de Podman/Docker. También debería ejecutarse:


En conjunto, los hallazgos más urgentes son la carrera de reserva, la falta de detección de solapamientos, el IDOR/autorización y la consistencia reserva-SMS.**
- **Dónde lo usé (parte, archivo o pregunta): Lo usé para la parte F3 del laboratorio**
- **Propósito (para qué lo necesitaba): Era necesario el uso de la IA para hacer la parte F3**
- **Qué hace (con mis palabras; línea a línea si es corto): Pide que actue como reevisor senior y detecte problemas en el código teniendo en cuenta el diseño SOLID, seguridad, pruebas y estilo **
- **Evidencia de ejecución: No aplica**
-->
