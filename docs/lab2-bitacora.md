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

Vuestro cálculo de V(G) para cancelar, el valor de Ruff para reservar y qué umbral de V(G)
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
PARTE D:
Se encuentra en docs/quality/PLAN-ACS.md y en
docs/adr/0001-arquitectura-hexagonal.md

PARTE E:

Clase de equivalencia de la hora de		✎ ¿Válida o no válida? 		✎ Representante elegido
inicio

Antes de la apertura				No válida			2026-12-14 07:30:00
Dentro del horario, en múltiplos de 15		Válida				2026-12-14 08:30:00
minutos
Después del último inicio permitido		No válida			2026-12-14 19:45:00
Minuto que no es múltiplo de 15			No válida			2026-12-14 10:49:00
Sábado o domingo				No válida			2026-12-13 10:00:00

Límite 				✎ Valor justo debajo 	✎ Valor en el límite 	✎ Valor justo encima
Apertura (08:00), con paso de	07:45		 	08:00			08:15
15 min
Último inicio (19:30), con paso	19:15			19:30			19:45
de 15 min

Lo demás de la parte E hecho en tests/caracterizacion/test_horario.py, tests/caracterizacion/test_reservar.py
En la evidencia se ve como la suite de caracterización está entera en verde.

PARTE F:
Esta todo en docs/revision-estructural.md
Prueba del dialogo con la ia en docs/evidencias/lab2/E8_revision-ia.md


## Sesión 3 (Partes G y H)
Parte G, en las evidencias se ve como todas las pruebas están en verde.
Cálculo:
car 25 pruebas, media 1.448, 57.9 ms/prueba
uni 16 pruebas, media 0.051, 3.2 ms/prueba

Cuando citas-api tenga 400 pruebas, ¿cuánto tardará la suite si todas fueran como las de
caracterización y cuánto si el 90 % fueran unitarias?
N = 400 pruebas, f = 0.9, tc = 57.9 ms, tu = 3.2 ms

Ttodas = 400 * 57.9 = 23160 ms, 23.16 segundos

Tpiramide = 0.9 * 400 * 3.2 + (1 - 0.9) * 400 * 57.9 = 3468 ms,  3.468 segundos

Cociente: 23160 / 3468 = 6.678, El cociente esta entre 1 y tc/tu = 57.9 / 3.2 = 18.09

Con la pirámide la suite tardaría 3.468 segundos en vez de 23.16 segundos, la suite unitaria cumple el requisito RC-3 de capacidad para ser probado, porque establecí un límite de mayor o igual a 10 ms

PARTE H:
Hecha en docs/adr/0002-arquitectura-como-prueba.md

## Sesión 4 (Partes I y J)
PARTE I:
Hecha en docs/adr/0003-eliminar-python-multipart.md

Estan todas las pruebas de lo realizado en la parte I

hola buenas tardes
