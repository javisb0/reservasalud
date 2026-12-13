# ADR-0003: Eliminar python multipart

- **Estado:** aceptada
- **Fecha:** 13/12/2026
- **Decisores:** Autor

## Contexto
El gate G1 (SCA con Trivy) bloqueó el Pull Request ci/gates-g0-g2: `requirements.txt fija python-multipart 0.0.17, que tiene 4 vulnerabilidades de severidad alta y ninguna crítica.


## Opciones consideradas
1. Actualizar a una versión corregida
2. Eliminarla
3. Aceptar el riesgo

## Decisión
Elegimos la opción 2 porque no hay nada en nuestro repositorio que dependa de python multipart, como genera conflictos con simplemente borrarla se soluciona el problema y no agregamos ningún problema más.

## Consecuencias
- Positivas: G1 pasa a verde, no hay ningún problema con borrar python multipart porque nada depende de él.
- Negativas (lo que aceptamos pagar): Dependemos de que grep y pip show no pasen por alto un uso indirecto de python multipart.
- Cómo sabremos si nos equivocamos (indicador y umbral): Cualquier fallo de las pruebas de caracterización o de arranque con un mensaje que mencione python-multipart en CI significa que sí se usaba.
