from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class TextoEntrada(BaseModel):
    texto: str
    objetivo_minutos: int | None = None

@app.post("/analizar")
def analizar_texto(data: TextoEntrada):
    texto = data.texto
    objetivo_minutos = data.objetivo_minutos

    palabras = len(texto.split())
    minutos = palabras / 200
    segundos = int(minutos * 60)

    resultado = {
        "palabras": palabras,
        "minutos_estimados": round(minutos, 2),
        "segundos_estimados": segundos,
        "objetivo": objetivo_minutos,
        "mensaje_objetivo": None
    }

    if objetivo_minutos:
        objetivo_palabras = objetivo_minutos * 200
        diferencia = palabras - objetivo_palabras
        if diferencia == 0:
            resultado["mensaje_objetivo"] = f"✅ Perfecto: coincide con el objetivo de {objetivo_palabras} palabras."
        elif diferencia > 0:
            resultado["mensaje_objetivo"] = f"⚠️ Te pasaste por {diferencia} palabras (objetivo: {objetivo_palabras})."
        else:
            resultado["mensaje_objetivo"] = f"⚠️ Te faltan {-diferencia} palabras (objetivo: {objetivo_palabras})."

    return resultado
