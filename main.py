"""
Punto de entrada del proyecto.

Modos de uso:

1) MODO INTERACTIVO (sin argumentos):
      python main.py

- Pregunta si quiero ENCRIPTAR o DECRIPTAR.
- Pide la cadena de entrada.
- Ejecuta la máquina mostrando el PROCESO paso a paso:
      * paso
      * estado
      * contenido de la cinta
      * posición de la cabeza

2) MODO RÁPIDO (con argumentos, como antes):

a) Usando encrypt / decrypt:
      python main.py encrypt "3#ROMA NO FUE CONSTRUIDA EN UN DIA."
      python main.py decrypt "3#URPD QR IXH FRQVWUXLGD HQ XQ GLD."

b) Usando ruta a un JSON:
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
   - Quito blancos '_' al final, que son relleno interno.
   """
   return cinta.rstrip("_")


def mostrar_configuracion(mt: TuringMachine, paso: int) -> None:
   """
   Imprimo una configuración de la MT:
   - número de paso
   - estado actual
   - cinta completa
   - posición de la cabeza marcada con '^'
   """
   cinta_str = "".join(mt.tape)
   # Línea con la cabeza: espacios hasta la posición de la cabeza y luego '^'
   head_line = " " * mt.head + "^"

   print(f"Paso {paso} | Estado = {mt.current_state}")
   print("Cinta:", cinta_str)
   print("       " + head_line)
   print("-" * 60)


def ejecutar_con_traza(ruta_maquina: str, entrada: str, max_steps: int = 500) -> None:
   """
   Ejecuta la máquina de Turing mostrando la traza paso a paso.
   Uso este modo en la versión interactiva.
   """
   mt = cargar_maquina_desde_json(ruta_maquina)
   mt.reset(entrada)

   print("\n=== EJECUCIÓN CON TRAZA ===")
   print(f"Máquina: {ruta_maquina}")
   print(f"Entrada inicial: {entrada}")
   print("=" * 60)

   paso = 0
   mostrar_configuracion(mt, paso)

   while paso < max_steps:
      pudo = mt.step()
      paso += 1
      mostrar_configuracion(mt, paso)
      if not pudo:
         break

   cinta_cruda = mt.get_tape_contents()
   cinta_limpia = limpiar_cinta(cinta_cruda)

   print("\n=== RESULTADO FINAL ===")
   print("Estado final:", mt.current_state)
   print("¿Aceptada?:", mt.is_accepted())
   print("Cinta final (cruda):")
   print(cinta_cruda)
   print("Cinta final (limpia):")
   print(cinta_limpia)
   print("=========================\n")


def modo_interactivo() -> None:
   """
   Modo interactivo:
   - Pregunto si se quiere encriptar o desencriptar.
   - Pido la cadena.
   - Muestro la ejecución paso a paso.
   """
   print("=== MODO INTERACTIVO: MÁQUINA DE TURING Cifrado César ===")
   print("Elige una opción:")
   print("  1) Encriptar")
   print("  2) Desencriptar")
   print("  0) Salir")

   opcion = input("Opción: ").strip()

   if opcion == "0":
      print("Saliendo...")
      return
   elif opcion == "1":
      ruta_maquina = "machines/encrypt_tm.json"
      print("\nSeleccionado: ENCRIPTAR")
   elif opcion == "2":
      ruta_maquina = "machines/decrypt_tm.json"
      print("\nSeleccionado: DESENCRIPTAR")
   else:
      print("Opción inválida.")
      return

   print("\nIngresa la cadena completa, incluyendo la llave y el '#'.")
   print('Ejemplo: 3#ROMA NO FUE CONSTRUIDA EN UN DIA.')
   entrada = input("Cadena de entrada: ").rstrip("\n")

   if not entrada:
      print("No ingresaste ninguna cadena. Saliendo.")
      return

   ejecutar_con_traza(ruta_maquina, entrada)


def modo_rapido(argv: list[str]) -> None:
   """
   Modo rápido (como antes), usando argumentos de línea de comandos.
   No muestra traza detallada, solo el resultado final.
   """
   if len(argv) < 3:
      print("Uso:")
      print("  python main.py            # modo interactivo")
      print("  python main.py encrypt \"3#ROMA ...\"")
      print("  python main.py decrypt \"3#URPD ...\"")
      print("  python main.py <ruta_maquina.json> <cadena_entrada>")
      sys.exit(1)

   modo_o_ruta = argv[1]
   entrada = argv[2]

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


def main() -> None:
   """
   Si no hay argumentos → modo interactivo con traza.
   Si hay argumentos → modo rápido (como antes).
   """
   if len(sys.argv) == 1:
      modo_interactivo()
   else:
      modo_rapido(sys.argv)


main()
