# ADR-0001: Adoptar arquitectura hexagonal

- **Estado:** aceptada
- **Fecha:** 2026-12-12
- **Decisores:** Autor (Javier Sarabia Bernal)

## Contexto
Actualmente, el microservicio citas-api acopla en un mismo módulo  las reglas de negocio, la validación de entradas HTTP , el acceso a base de datos  y el envío de notificaciones.

Las mediciones de la línea base (Parte C) evidencian los problemas derivados de este acoplamiento:
- Alta complejidad ciclomática: La función reservar alcanza un valor **V(G) = 13**, superando el umbral máximo recomendado de V(G) ≤ 10 definido en el Plan de Calidad.
- Deuda técnica acumulada: SonarCloud detecta 35 issues de mantenibilidad (1h 29min de deuda técnica) y 7 security issues, además del manejo acoplado de excepciones HTTP dentro de la lógica de servicio.
- Dificultad para las pruebas: La pirámide de pruebas definida en el Plan de Calida exige que el 70 % sean pruebas unitarias rápidas y aisladas, algo inviable si la lógica de negocio depende directamente de una base de datos PostgreSQL y un servidor SMTP reales.

## Opciones consideradas
1. Arquitectura hexagonal: Separar el dominio y los casos de uso de los adaptadores de entrada (API REST FastAPI) y de salida (repositorios PostgreSQL y servicio de correo SMTP) mediante interfaces o protocolos.
2. Arquitectura en capas tradicional: Separar los archivos por capas técnicas, pero manteniendo dependencias directas desde el servicio hacia los modelos/librerías de base de datos.
3. No hacer nada

## Decisión
Elegimos la opción 1 porque permite aislar completamente las reglas de negocio de citas-api frente a detalles. Esto facilita reducir la complejidad ciclomática de funciones crítica, permite ejecutar pruebas unitarias en milisegundos usando adaptadores en memoria para cumplir la pirámide de pruebas, y prepara el sistema para futuras evoluciones  sin afectar al núcleo.

## Consecuencias
- Positivas: Los casos de uso pueden probarse de forma aislada, Cada clase y método asume una única responsabilidad.
- Negativas (lo que aceptamos pagar): Mayor número de archivos y código repetitivo
- Cómo sabremos si nos equivocamos (indicador y umbral): Si alguna función del dominio tiene una complejidad V(G) mayor a 10
