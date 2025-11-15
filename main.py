# main.py

"""
Punto de entrada del proyecto.

Aquí cargo una máquina de Turing desde un archivo JSON,
le paso una cadena de entrada y muestro el resultado.

Soporta dos formas de uso:

1) Modo cómodo (encrypt/decrypt):
   python main.py encrypt "3#ROMA NO FUE CONSTRUIDA EN UN DIA."
   python main.py decrypt "3#URPD QR IXH FRQVWUXLGD HQ XQ GLD."

2) Modo genérico (ruta a cualquier JSON):
   python main.py machines/encrypt_tm.json "3#ROMA ..."
"""

import json
import sys
from pathlib import Path

from turing_machine import TuringMachine


def cargar_maquina_desde_json(ruta_json: str) -> TuringMachine:
   """
   Cargo la descripción de la máquina de Turing desde un archivo JSON
   y construyo el objeto TuringMachine.
   """
   ruta = Path(ruta_json)
   if not ruta.exists():
      print(f"Error: no encuentro el archivo {ruta_json}")
      sys.exit(1)

   with ruta.open("r", encoding="utf-8") as f:
      data = json.load(f)

   return TuringMachine.from_dict(data)


def limpiar_cinta(cinta: str) -> str:
   """
   Limpio la cinta para mostrarla:
   - Quito blancos '_' al final, que son solo relleno interno.
   """
   return cinta.rstrip("_")


def main():
   """
   Decido qué máquina cargar dependiendo de los argumentos.

   Casos:
   python main.py encrypt "cadena"
   python main.py decrypt "cadena"
   python main.py machines/otra_maquina.json "cadena"
   """
   if len(sys.argv) < 3:
      print("Uso:")
      print("  python main.py encrypt \"3#ROMA ...\"")
      print("  python main.py decrypt \"3#URPD ...\"")
      print("  python main.py <ruta_maquina.json> <cadena_entrada>")
      sys.exit(1)

   modo_o_ruta = sys.argv[1]
   entrada = sys.argv[2]

   # Modo cómodo: encrypt / decrypt
   if modo_o_ruta.lower() == "encrypt":
      ruta_maquina = "machines/encrypt_tm.json"
   elif modo_o_ruta.lower() == "decrypt":
      ruta_maquina = "machines/decrypt_tm.json"
   else:
      # Modo genérico: asumo que me dieron la ruta del JSON
      ruta_maquina = modo_o_ruta

   mt = cargar_maquina_desde_json(ruta_maquina)
   mt.reset(entrada)
   mt.run()

   cinta_cruda = mt.get_tape_contents()
   cinta_limpia = limpiar_cinta(cinta_cruda)

   print("Máquina usada:", ruta_maquina)
   print("Estado final:", mt.current_state)
   print("¿Aceptada?:", mt.is_accepted())
   print("Cinta final (cruda):")
   print(cinta_cruda)
   print("Cinta final (limpia):")
   print(cinta_limpia)



main()
