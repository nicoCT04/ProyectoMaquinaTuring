"""
Simulador genérico de Máquina de Turing.

Aquí implemento una máquina de Turing determinista de una sola cinta.
Sólo permito las operaciones básicas: leer símbolo, escribir símbolo,
mover la cabeza (L/R) y cambiar de estado.
"""

from dataclasses import dataclass
from typing import Dict, Tuple, List, Set, Any


Direction = str  # "L", "R" o "S" (stay, opcional)


@dataclass
class Transition:
   """
   Representa una transición de la MT.

   (estado_actual, simbolo_leido) -> (estado_siguiente, simbolo_escrito, movimiento)
   """
   next_state: str
   write_symbol: str
   direction: Direction  # "L", "R" o "S"


class TuringMachine:
   """
   Clase que simula una Máquina de Turing de una cinta.

   La cinta la represento como una lista dinámica de símbolos.
   Si me muevo fuera de los límites, extiendo la lista y relleno con el símbolo blanco.
   """

   def __init__(
      self,
      states: Set[str],
      input_alphabet: Set[str],
      tape_alphabet: Set[str],
      blank_symbol: str,
      initial_state: str,
      accept_states: Set[str],
      transitions: Dict[Tuple[str, str], Transition],
   ) -> None:
      # Conjunto de estados
      self.states = states
      # Alfabeto de entrada (no lo uso para simular, pero lo guardo para validaciones)
      self.input_alphabet = input_alphabet
      # Alfabeto de cinta
      self.tape_alphabet = tape_alphabet
      # Símbolo blanco
      self.blank_symbol = blank_symbol
      # Estado inicial
      self.initial_state = initial_state
      # Conjunto de estados de aceptación
      self.accept_states = accept_states
      # Función de transición δ
      self.transitions = transitions

      # Configuración de la cinta/cabeza/estado actual
      self.tape: List[str] = []
      self.head: int = 0
      self.current_state: str = initial_state

   @classmethod
   def from_dict(cls, data: Dict[str, Any]) -> "TuringMachine":
      """
      Construyo la MT a partir de un diccionario (por ejemplo, cargado de JSON).
      """
      states = set(data["states"])
      input_alphabet = set(data["input_alphabet"])
      tape_alphabet = set(data["tape_alphabet"])
      blank_symbol = data["blank_symbol"]
      initial_state = data["initial_state"]
      accept_states = set(data["accept_states"])

      # Transiciones: las guardo como (estado, simbolo) -> Transition(...)
      transitions: Dict[Tuple[str, str], Transition] = {}
      raw_transitions: Dict[str, Dict[str, List[str]]] = data["transitions"]

      # Formato esperado:
      # "estado,simbolo" : ["estado_siguiente", "simbolo_escrito", "D"]
      for key, value in raw_transitions.items():
         # Permitimos tanto string "q0,A" como lista ["q0", "A"] dependiendo de cómo lo armemos
         if isinstance(key, str) and "," in key:
               state, symbol = key.split(",", 1)
         elif isinstance(key, list) and len(key) == 2:
               state, symbol = key
         else:
               raise ValueError(f"Clave de transición inválida: {key}")

         next_state, write_symbol, direction = value
         transitions[(state, symbol)] = Transition(
               next_state=next_state,
               write_symbol=write_symbol,
               direction=direction,
         )

      return cls(
         states=states,
         input_alphabet=input_alphabet,
         tape_alphabet=tape_alphabet,
         blank_symbol=blank_symbol,
         initial_state=initial_state,
         accept_states=accept_states,
         transitions=transitions,
      )

   def reset(self, input_string: str) -> None:
      """
      Reinicio la máquina con una nueva cadena de entrada en la cinta.
      La cinta empieza con la cadena en las primeras celdas y luego blancos.
      """
      self.tape = list(input_string)
      if not self.tape:
         # Si la entrada está vacía, al menos dejo un blanco.
         self.tape = [self.blank_symbol]
      self.head = 0
      self.current_state = self.initial_state

   def _ensure_tape_index(self, index: int) -> None:
      """
      Me aseguro de que el índice exista en la cinta.
      Si el índice es negativo, extiendo por la izquierda.
      Si es mayor o igual a len(tape), extiendo por la derecha.
      """
      if index < 0:
         # Extiendo a la izquierda: agrego blancos al inicio
         needed = -index
         self.tape = [self.blank_symbol] * needed + self.tape
         # Ajusto la cabeza: se desplaza hacia la derecha
         self.head += needed
      elif index >= len(self.tape):
         # Extiendo a la derecha
         needed = index - len(self.tape) + 1
         self.tape.extend([self.blank_symbol] * needed)

   def step(self) -> bool:
      """
      Realizo un solo paso de la máquina.
      Devuelvo True si la máquina pudo aplicar una transición,
      False si no hay transición definida (la máquina se detiene).
      """
      # Si ya estoy en un estado de aceptación, no sigo
      if self.current_state in self.accept_states:
         return False

      # Me aseguro de que la posición de la cabeza exista en la cinta
      self._ensure_tape_index(self.head)

      current_symbol = self.tape[self.head]
      key = (self.current_state, current_symbol)

      if key not in self.transitions:
         # No hay transición definida: la máquina se detiene
         return False

      transition = self.transitions[key]

      # Escribo el símbolo
      self.tape[self.head] = transition.write_symbol
      # Cambio de estado
      self.current_state = transition.next_state

      # Muevo la cabeza
      if transition.direction == "L":
         self.head -= 1
      elif transition.direction == "R":
         self.head += 1
      elif transition.direction == "S":
         # Me quedo en la misma celda
         pass
      else:
         raise ValueError(f"Dirección de movimiento inválida: {transition.direction}")

      return True

   def run(self, max_steps: int = 10_000) -> None:
      """
      Ejecuto la máquina hasta que se detenga o alcance un máximo de pasos.
      Uso max_steps para evitar ciclos infinitos.
      """
      steps = 0
      while steps < max_steps and self.step():
         steps += 1

   def get_tape_contents(self) -> str:
      """
      Devuelvo el contenido "útil" de la cinta como una cadena.
      Aquí simplemente uno toda la cinta, pero se puede recortar blancos si se quiere.
      """
      return "".join(self.tape)

   def is_accepted(self) -> bool:
      """
      Indico si la máquina terminó en un estado de aceptación.
      """
      return self.current_state in self.accept_states
