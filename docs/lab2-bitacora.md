# Bitácora del Lab 2 · ReservaSalud

Una entrada por sesión: qué hice, qué medí, qué me bloqueó y cómo lo resolví.
Las cifras que pide la guía se copian aquí; el anexo de evidencias las referencia.

## Sesión 1 (Partes 0 a C)

PARTE C
Medida (dónde está) 					✎ Valor 			✎ Qué os dice
Lines of Code (Overview)				431				431 Lines of code
Maintainability rating y número de issues		A y 35				Maintainability rating A, Issues 35
Overall code(Overview)						
Technical Debt (Measures → Maintainability)		1h 29				Technical debt 1h 29
Technical Debt Ratio (Measures →			0.7%				Debt radio 0.7%
Maintainability)
Security issues y Security Hotspots (Overview)		7 y 0				7 Security issues y 0 security hotspots
Duplications (Overview)					0.0%				0.0% Overall code

Vuestro cálculo de V(G) para `cancelar`, el valor de Ruff para `reservar` y qué umbral de V(G)
propondríais para el código nuevo (y por qué)
V(G) = 4 + 1 = 5, el valor de Ruff para reservar es 13, propondría un máximo de 10 de V(G) para que el código no sea muy complejo.

Archivo 				✎ Cambios(commits)	✎ Suma de V(G) de sus funciones 	✎ Cambios × V(G)
src/citas_api/servicio_citas.py		10			23					230
src/citas_api/main.py			3			0					0

Vuestro cálculo completo y vuestra respuesta a la pregunta del paso 6. Copiad el cálculo también en la bitácora
D/(c x L)
L = 431, D = 89, c = 30/431= 0.0696
89/(0.0696 * 431) = 2.966

¿Qué severidad le habéis asignado y por qué? Según el plan de ReservaSalud (Tema 3, §3.8.4, pág. 155:
crítica 48 h · alta 7 días), ¿de cuánto tiempo disponéis para corregirla? ¿La detectó SonarQube en C.1, y
cómo la clasificó?
Le he asignado una severidad crítica porque puede suponer un problema muy grave (Es una vulnerabilidad muy fácil de explotar), al clasificarla como severidad crítica, disponemos de 48 horas para solucionar el problema. Si, la detectó, y la puso como blocker (Bloqueante).

## Sesión 2 (Partes D a F)


## Sesión 3 (Partes G y H)

## Sesión 4 (Partes I y J)
