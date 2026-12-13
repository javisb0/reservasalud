# Plan de ACS · ReservaSalud · v0.0 (plantilla)

<!--
Estructura de las diapositivas 3.8.3 (contenido mínimo de cada sección) y 3.8.4
(extracto del plan v3.2 de ReservaSalud) del Tema 3.
Este documento explica el QUÉ y el PORQUÉ. El CÓMO ejecutable vive en el repositorio:
.github/workflows/, .pre-commit-config.yaml, pyproject.toml, sonar-project.properties...
Cada cambio de este plan se hace por Pull Request, como el código.
-->

| Versión | Fecha | Autor | Cambios |
|v0.1|11/12/26|Javier Sarabia|---|
| 0.0 | — | — | Plantilla vacía |

## 1. Propósito, alcance y contexto  ·  Lab 2
citas-api es un servicio encargado de la gestión de citas médicas. Complejidad ciclomática: crear_tablas = 3, reservar=13, cancelar=5, historial=2
Tamaño y duplicación: 431 líneas de código con 0.0 % de duplicación.
Mantenibilidad (SonarCloud): Calificación A, 35 issues de mantenibilidad, deuda técnica de 1h 29min.
Seguridad (SonarCloud): 7 Security issues y 0 Security Hotspots.

| ID | Característica · subcaracterística | Requisito medible | Cómo se mide (evidencia) |
|---|---|---|---|
| RC-1 | Seguridad · Confidencialidad | 0 vulnerabilidades altas o críticas abiertas más allá del plazo de ##8 | Semgrep y Trivy en G1, SonarQube Cloud en G2 |
| RC-2 | Mantenibilidad · Modularidad | 0 contratos de arquitectura rotos en main | import-linter en G0 y G1 |
| RC-3 | Mantenibilidad · Capacidad para ser probado | Las reglas de negocio se prueban sin Docker, base de datos ni red, con ≤ 10 ms de media por prueba unitaria | pytest -m "not caracterizacion" sin make servicios, scripts/medir_suites.sh |
| RC-4 | Mantenibilidad · Capacidad para ser probado | La regla de cancelación de 24 h, reloj inyectado y pruebas de valor límite (24 h 1 min, 24 h, 23 h 59 min) | tests/unit/test_casos_de_uso.py::test_regla_de_24_horas |

## 2. Marco normativo  ·  Lab 2
Pruebas: Prohibido usar datos de bases de datos reales de pacientes, todos los entornos de desarrollo emplean datos anónimos.
Registros: Los logs de citas-api no deben registrar datos clínicos, diagnósticos ni identificadores personales innecesarios.
Prompts a la IA: No se introducen datos personales, credenciales ni información confidencial en herramientas de IA generativa, solo fragmentos técnicos o código descontextualizado, documentando su uso en docs/lab2-ia.md.

## 3. Organización y roles  ·  Lab 2
Actividad / Entregable					Autor (Estudiante)	Revisor asignado (Compañero)	Profesor (Tech Lead)
Desarrollo de código, tests y refactorización		R			C				I
Documentación del Plan de Calidad y declaración IA	R			C				A
Revisión de Pull Request (código y cumplimiento DoD)	C			R				A
Aprobación final de merges a rama principal / hitos	I			C				A / R


## 4. Objetivos de calidad (SLI, SLO y presupuesto de error)  ·  Lab 5
<!-- Se completa en el Lab 5. -->

## 5. Estándares y Definition of Done  ·  Lab 2
La definition of done es: Todoos los commits siguen el formato estándar, el PR referencia el issue, todos los gates en verde, caracterización en verde y uso responsable de la IA (No dejar que haga los commits).

## 6. Estrategia de pruebas  ·  Lab 2 (inicio) y Lab 3
Base: Pruebas unitarias, rápidas y aisladas sobre la lógica de negocio simulando dependencias externas.
Nivel intermedio: Pruebas de integración y caracterización, verificación de endpoints de FastAPI contra base de datos PostgreSQL.
Cima: Flujos completos de usuario (reservar → consultar historial → cancelar) ejecutados en el entorno desplegado con Docker Compose.

## 7. Quality Gates  ·  Lab 2 (G0–G3), Lab 3 (G5), Lab 4 (G4), Lab 5 (G6)


## 8. Seguridad y cadena de suministro  ·  Lab 2 y Lab 4
Plazos de corrección por severidad:
Crítica: 48 horas máx
Alta: 7 días máx
Media / Baja: planificación ordinaria

## 9. Despliegue y gestión de cambios  ·  Lab 4

## 10. Observabilidad e incidentes  ·  Lab 5

## 11. Fiabilidad y resiliencia  ·  Lab 5

## 12. Métricas e informes  ·  Lab 2 (línea base) y Lab 5
	
Métrica					Herramienta	Línea Base (Parte C)	Objetivo	Versión v1.0.0 (Parte J)
Líneas de código (LoC)			SonarCloud	431			Informativa	(Rellenar en Parte J)
Complejidad ciclomática máx. V(G)	Ruff (C901)	13 (reservar)		≤ 10		(Rellenar en Parte J)
Errores de linter (ruff check)		Ruff		1 (B904)		0		(Rellenar en Parte J)
Maintainability Rating / Issues		SonarCloud	A / 35 issues		A / ≤ 10 issues	(Rellenar en Parte J)
Deuda Técnica / Ratio			SonarCloud	1h 29min (0.7%)		≤ 30min (< 1%)	(Rellenar en Parte J)
Security Issues / Hotspots		SonarCloud	7 / 0			0 / 0		(Rellenar en Parte J)
Duplicación de código (%)		SonarCloud	0.0%			< 3.0%		(Rellenar en Parte J)

## 13. Riesgos  ·  Lab 2
Riesgo = Bus factor = 1: El conocimiento técnico del código o del entorno recae en un único integrante; si falta o se bloquea, se paraliza el desarrollo. Probabilidad media e impacto alto
Plan = Documentar decisiones y procedimientos en docs/, exigir revisiones cruzadas en todos los PR y mantener el código modular con V(G) ≤ 10.
Riesgo = Regresión al refactorizar lógica compleja: Al dividir reservar (V(G)=13) se altera algún caso borde de validación de fechas o solapamiento. Probabilidad media e impacto alto
Plan = Ejecutar previamente tests de caracterización que blinden el comportamiento actual antes de modificar el código.
Riesgo = Exposición accidental de credenciales o datos: Subir tokens (SONAR_TOKEN) o datos sensibles al repositorio público/compartido. Probabilidad baja e impacto muy alto.
Plan = Uso estricto de .env en .gitignore, GitHub Secrets para CI y revisión manual obligatoria en el DoD.

## 14. Mejora continua y revisión  ·  Lab 2

Periodicidad: El Plan de Calidad se revisa al finalizar cada hito de laboratorio o de forma extraordinaria si cambia el alcance normativo o técnico del proyecto.
Aprobación: Los cambios son propuestos por el Autor, revisados por el Revisor asignado y aprobados formalmente por el Profesor.
Trazabilidad e historial: Todas las modificaciones quedan registradas en el historial de commits de Git sobre este documento y vinculadas a su correspondiente Pull Request e Issue en GitHub.
