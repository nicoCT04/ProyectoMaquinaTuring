"""
Generador de la máquina de Turing para ENCRIPTAR con Cifrado César.

La máquina resultante:
- Lee la llave en la primera celda (dígito '1'..'9' o letra 'A'..'Z').
- Pasa a un estado específico para esa llave k.
- Recorre el resto de la cinta y rota las letras A-Z k posiciones.
- Deja espacios, '#', dígitos y '.' sin cambios.
- Se detiene en aceptación al encontrar blanco.
"""

import json
from pathlib import Path


def construir_maquina_encriptar() -> dict:
   # Letras A-Z
   letters = [chr(i) for i in range(ord("A"), ord("Z") + 1)]
   # Dígitos (para llave numérica o si aparecen en el mensaje)
   digits = [str(i) for i in range(10)]
   # Símbolos especiales que vamos a permitir en el input
   specials = ["#", " ", "."]
   input_alphabet = letters + digits + specials
   # Alfabeto de cinta = alfabeto de entrada + blanco
   tape_alphabet = input_alphabet + ["_"]
   blank_symbol = "_"

   # Estados: q0 (inicio), q_accept (aceptación) y uno por cada llave
   states = ["q0", "q_accept"]
   transitions = {}

   def add_transition(state: str, symbol: str,
                     next_state: str, write_symbol: str, direction: str) -> None:
      """
      Agrega una transición (estado, símbolo) -> (estado_siguiente, símbolo_escrito, movimiento).
      """
      key = f"{state},{symbol}"
      if key in transitions:
         # Esto me ayuda a detectar errores al generar la tabla
         raise ValueError(f"Transición duplicada para {key}")
      transitions[key] = [next_state, write_symbol, direction]

   # Posibles llaves:
   # - dígitos '1'..'9' → k = valor numérico
   # - letras 'A'..'Z'  → k = posición de la letra, con 'A' = 0, 'B' = 1, 'C' = 2, 'D' = 3, etc.
   key_symbols = []

   # Llaves numéricas
   for d in "123456789":
      key_symbols.append((d, int(d)))

   # Llaves en forma de letra
   for i, L in enumerate(letters):
      # Ejemplo: key = 'D' → k = 3 (coincide con el ejemplo del enunciado)
      k = i
      key_symbols.append((L, k))

   # Para cada símbolo de llave, creo un estado de trabajo y sus transiciones
   for sym, k in key_symbols:
      state = f"q_k{k}_{sym}"  # nombre del estado asociado a esa llave
      states.append(state)

      # Desde q0, si leo la llave 'sym', salto a este estado y avanzo a la derecha
      add_transition("q0", sym, state, sym, "R")

      # En el estado de trabajo, proceso el resto del mensaje
      # 1) Para letras A-Z aplico el corrimiento César con llave k
      for c in letters:
         offset = (ord(c) - ord("A") + k) % 26
         new_c = chr(ord("A") + offset)
         add_transition(state, c, state, new_c, "R")

      # 2) Para símbolos no letra, solo copio y avanzo
      for c in digits + [" ", ".", "#"]:
         add_transition(state, c, state, c, "R")

      # 3) Si encuentro blanco, termino en aceptación
      add_transition(state, "_", "q_accept", "_", "S")

   # Armo el diccionario final para el JSON
   machine = {
      "states": states,
      "input_alphabet": input_alphabet,
      "tape_alphabet": tape_alphabet,
      "blank_symbol": blank_symbol,
      "initial_state": "q0",
      "accept_states": ["q_accept"],
      "transitions": transitions,
   }

   return machine


def main():
   """
   Construyo la máquina de encriptación y la guardo en machines/encrypt_tm.json.
   """
   machine = construir_maquina_encriptar()

   output_path = Path("machines/encrypt_tm.json")
   output_path.parent.mkdir(exist_ok=True)

   with output_path.open("w", encoding="utf-8") as f:
      json.dump(machine, f, indent=2)

   print("Máquina de ENCRIPTACIÓN generada en:", output_path)



main()
