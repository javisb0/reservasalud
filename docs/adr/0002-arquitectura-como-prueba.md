# ADR-0002: Arquitectura como prueba

- **Estado:** aceptada 
- **Fecha:** 13/12/2026
- **Decisores:** Autor

## Contexto
La ADR-0001 decidió que el dominio de citas-api no depende de la tecnología (HTTP, base de datos,
SMS, reloj). Una decisión escrita en un documento no impide que alguien la rompa con un
import en una revisión con prisa. 

Tras la refactorización a puertos y adaptadores, el dominio y los casos de uso ya no importan tecnología. Las pruebas unitarias con dobles se ejecutan sin Docker a 3,2 ms por prueba, frente a 57,9 ms por prueba de caracterización. Esa ventaja se pierde si un
import sqlalchemy vuelve a colarse en dominio/ o en aplicacion/.

## Opciones consideradas
1. import-linter con contratos en pyproject.toml
2. Revisión manual en los pull request
3. No hacer nada

## Decisión
Elegimos la opción 3 porque es la opción más barata que cubre las dependencias transitivas. Cada excepción que se quiera añadir deberá justificarse en una ADR

## Consecuencias
- Positivas: Una dependencia prohibida falla al instante en mi maquina, se detectan rápidamente
- Negativas (lo que aceptamos pagar): Una dependencia nueva de desarrollo y una configuración que mantener en pyproject.toml además de falsos positivos puntuales
- Cómo sabremos si nos equivocamos (indicador y umbral):
lint-imports termina siempre con 3 contratos cumplidos y 0 rotos, cuando se rompa al menos 1 contrato sabremos que hemos fallado.