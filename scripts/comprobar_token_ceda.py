"""Comprueba el token CEDA contra el endpoint oficial TOKEN_CHECK.

Uso: CEDA_TOKEN=... python scripts/comprobar_token_ceda.py
Sale 0 si CEDA confirma la autenticación; 1 en caso contrario.
El token va solo por entorno, nunca en código ni en git.
"""
import os
import sys
import urllib.request

URL = "https://dap.ceda.ac.uk/badc/ARCHIVE_INFO/ACCESS_TEST/RESTRICTED/TOKEN_CHECK"

if __name__ == "__main__":
    import re
    crudo = os.environ.get("CEDA_TOKEN", "")
    # Al copiar desde la web se cuelan etiquetas HTML, espacios y saltos
    # de línea en mitad del token: se limpia solo, sin tocar el token.
    token = re.sub(r"<[^>]+>", "", crudo)
    token = re.sub(r"\s+", "", token)
    if not token:
        print("Falta CEDA_TOKEN en el entorno.")
        raise SystemExit(1)
    if token != crudo.strip():
        print("Aviso: el secreto traía etiquetas o espacios; limpiado.")
    peticion = urllib.request.Request(
        URL, headers={"Authorization": f"Bearer {token}"})
    try:
        with urllib.request.urlopen(peticion, timeout=60) as respuesta:
            cuerpo = respuesta.read().decode(errors="replace")
            estado = respuesta.status
    except Exception as error:
        print(f"CEDA no aceptó el token: {error}")
        raise SystemExit(1)
    if "Congratulations" in cuerpo:
        print("Token CEDA válido: autenticación confirmada por CEDA.")
        raise SystemExit(0)
    print(f"Token no válido (HTTP {estado}): CEDA devolvió otra cosa, "
          "probablemente la página de login.")
    raise SystemExit(1)
