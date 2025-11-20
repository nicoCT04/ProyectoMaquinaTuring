# Proyecto 3: Maquina de Turing - Cifrado Cesar

Teoria de la Computacion 2025

## Descripcion

Este proyecto consiste en la simulacion de una Maquina de Turing para encriptar y decriptar mensajes utilizando el cifrado Cesar.

El sistema implementa dos maquinas de Turing:
1. Una maquina para encriptar mensajes.
2. Una maquina para decriptar mensajes.

La implementacion respeta las restricciones de una Maquina de Turing tradicional, realizando unicamente operaciones de lectura, escritura, movimiento de cabezal y cambio de estado.

## Estructura del Proyecto

- `turing_machine.py`: Simulador generico de Maquina de Turing determinista de una sola cinta.
- `main.py`: Script principal para ejecutar la simulacion en modo interactivo o por linea de comandos.
- `build_encrypt_tm.py`: Script que genera la definicion (estados y transiciones) de la maquina de encriptacion y la guarda en `machines/encrypt_tm.json`.
- `build_decrypt_tm.py`: Script que genera la definicion de la maquina de decriptacion y la guarda en `machines/decrypt_tm.json`.
- `machines/`: Carpeta que contiene los archivos JSON con la estructura de las maquinas.

## Requisitos

- Python 3.x

## Instrucciones de Uso

Primero, asegurese de generar los archivos de configuracion de las maquinas ejecutando:

```bash
python build_encrypt_tm.py
python build_decrypt_tm.py
```

### Ejecucion

El programa `main.py` permite ejecutar las maquinas de Turing. El formato de entrada debe ser:
`LLAVE # MENSAJE`

Donde la llave puede ser un digito (1-9) o una letra (A-Z) que representa el desplazamiento.

#### Modo Interactivo

Ejecute el script sin argumentos y siga las instrucciones en pantalla:

```bash
python main.py
```

#### Modo Linea de Comandos

Puede especificar la operacion (`encrypt` o `decrypt`) y la cadena de entrada directamente.

**Ejemplo 1: Encriptacion Simple (Llave 1)**

Entrada: Llave 1, Mensaje "HOLA MUNDO"

```bash
python main.py encrypt "1 # HOLA MUNDO"
```

Salida esperada:
`1 # IPMB NVOEP`

**Ejemplo 2: ROT13 (Llave N = 13)**

El cifrado ROT13 es un caso especial del cifrado Cesar donde se rota 13 posiciones. Al ser el alfabeto de 26 letras, aplicar ROT13 dos veces devuelve el texto original.

Entrada: Llave N (13), Mensaje "PYTHON ES GENIAL"

```bash
python main.py encrypt "N # PYTHON ES GENIAL"
```

Salida esperada:
`N # CLGUBA RF TRAVNY`

**Ejemplo 3: Decriptacion con Simbolos (Llave 5)**

Los simbolos que no son letras (como numeros o puntuacion) se mantienen igual.

Entrada: Llave 5, Mensaje "JXYT JX ZSF UWZJGF 123."

```bash
python main.py decrypt "5 # JXYT JX ZSF UWZJGF 123."
```

Salida esperada:
`5 # ESTO ES UNA PRUEBA 123.`

## Detalles de Implementacion

La maquina de Turing lee el primer simbolo (la llave) y transita a un estado especifico que codifica la logica de rotacion para ese desplazamiento. Luego recorre la cinta caracter por caracter, aplicando la transformacion correspondiente (o copiando el simbolo si no es una letra) hasta encontrar un simbolo blanco, momento en el cual se detiene en un estado de aceptacion.
