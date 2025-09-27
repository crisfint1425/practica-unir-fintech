
# connect_openai.py
# -*- coding: utf-8 -*-
# Ejemplo mínimo para conectarse a OpenAI con el SDK oficial en Python.
# Requisitos:
#   pip install --upgrade openai
#   Exportar la variable de entorno OPENAI_API_KEY con tu clave.
#
# Uso:
#   Linux/macOS:  export OPENAI_API_KEY="sk-..."; python connect_openai.py
#   Windows (PowerShell):  setx OPENAI_API_KEY "sk-..."; python connect_openai.py
#
# Modelos recomendados:
#   - gpt-4o-mini  (rápido y económico)
#   - gpt-4.1-mini (razonamiento y herramientas)

from openai import OpenAI
import os
import sys

def main():
    # Crea el cliente leyendo la clave desde la variable de entorno OPENAI_API_KEY.
    # Si no está definida, mostramos un mensaje claro y salimos.
    if not os.getenv("OPENAI_API_KEY"):
        print("ERROR: La variable de entorno OPENAI_API_KEY no está definida.", file=sys.stderr)
        print("Configúrala con tu clave antes de ejecutar este script.", file=sys.stderr)
        sys.exit(1)

    client = OpenAI()  # Usa OPENAI_API_KEY desde el entorno

    # Prompt de prueba (puedes cambiarlo libremente)
    mensaje = "Escribe un haiku breve sobre la ciudad de Quito."

    try:
        # Llamada clásica a chat.completions (muy común y estable)
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Eres un asistente útil y conciso."},
                {"role": "user", "content": mensaje},
            ],
            temperature=0.7,
        )
        texto = resp.choices[0].message.content.strip()
        print("=== Respuesta del modelo ===")
        print(texto)

        # --- Alternativa opcional con el Responses API (descomenta si quieres probar) ---
        # r = client.responses.create(
        #     model="gpt-4o-mini",
        #     input=mensaje,
        # )
        # print("=== Respuesta (Responses API) ===")
        # print(r.output[0].content[0].text)

    except Exception as e:
        # Manejo de errores simple y explícito
        print(f"ERROR al llamar a OpenAI: {e}", file=sys.stderr)
        sys.exit(2)

if __name__ == "__main__":
    main()

