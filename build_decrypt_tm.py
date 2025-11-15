"""
Generador de la máquina de Turing para DECRIPTAR Cifrado César.

La máquina resultante:
- Lee la llave en la primera celda (dígito '1'..'9' o letra 'A'..'Z').
- Pasa a un estado específico para esa llave k.
- Recorre el resto de la cinta y rota las letras A-Z -k posiciones (inverso de encriptar).
- Deja espacios, '#', dígitos y '.' sin cambios.
- Se detiene en aceptación al encontrar blanco.
"""

import json
from pathlib import Path


def construir_maquina_decriptar() -> dict:
   letters = [chr(i) for i in range(ord("A"), ord("Z") + 1)]
   digits = [str(i) for i in range(10)]
   specials = ["#", " ", "."]
   input_alphabet = letters + digits + specials
   tape_alphabet = input_alphabet + ["_"]
   blank_symbol = "_"

   states = ["q0", "q_accept"]
   transitions = {}

   def add_transition(state: str, symbol: str,
                     next_state: str, write_symbol: str, direction: str) -> None:
      """
      Agrega una transición (estado, símbolo) -> (estado_siguiente, símbolo_escrito, movimiento).
      """
      key = f"{state},{symbol}"
      if key in transitions:
         raise ValueError(f"Transición duplicada para {key}")
      transitions[key] = [next_state, write_symbol, direction]

   key_symbols = []

   # Llaves numéricas
   for d in "123456789":
      key_symbols.append((d, int(d)))

   # Llaves en forma de letra
   for i, L in enumerate(letters):
      k = i
      key_symbols.append((L, k))

   # Para cada llave genero su estado de trabajo
   for sym, k in key_symbols:
      state = f"q_k{k}_{sym}"
      states.append(state)

      # Desde q0, al leer la llave, salto al estado asociado
      add_transition("q0", sym, state, sym, "R")

      # 1) Para letras A-Z aplico el corrimiento inverso: x -> x - k (mod 26)
      for c in letters:
         offset = (ord(c) - ord("A") - k) % 26
         new_c = chr(ord("A") + offset)
         add_transition(state, c, state, new_c, "R")

      # 2) Para símbolos no letra solo copio y avanzo
      for c in digits + [" ", ".", "#"]:
         add_transition(state, c, state, c, "R")

      # 3) Blanco → aceptación
      add_transition(state, "_", "q_accept", "_", "S")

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
   Construyo la máquina de decriptación y la guardo en machines/decrypt_tm.json.
   """
   machine = construir_maquina_decriptar()

   output_path = Path("machines/decrypt_tm.json")
   output_path.parent.mkdir(exist_ok=True)

   with output_path.open("w", encoding="utf-8") as f:
      json.dump(machine, f, indent=2)

   print("Máquina de DECRIPTACIÓN generada en:", output_path)


main()
