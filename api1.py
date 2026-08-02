from fastapi import FastAPI

app = FastAPI()

#  python -m fastapi dev api-1-konwerter-jednostek.py

# Zadanie: Konwerter temperatur (Celsjusz -> Fahrenheit) 🌡️
# TODO: Stwórz endpoint HTTP GET o ścieżce "/konwertuj/celsius-fahrenheit"
# 1. Funkcja powinna przyjmować parametr zapytania (Query Parameter) `celsius` typu `float`.
# 2. Oblicz temperaturę w stopniach Fahrenheita według wzoru: (celsius * 1.8) + 32
# 3. Zwróć słownik JSON z podaną wartością w Celsjuszach oraz wyliczonym wynikiem.
# 
# Przykład dla /konwertuj/celsius-fahrenheit?celsius=20
# -> {"celsius": 20.0, "fahrenheit": 68.0}

@app.get("/")
def readme():
    return {

        "celsius to fahrenheit": "/ctof/[number]",
        "fahrenheit to celsius": "/ftoc/[number]",
        "kilometers to miles": "/ktom/[number]",
        "miles to kilometers": "/mtok/[number]"
    }

# celsius <--> fahrenheit

# celsius --> fahrenheit
@app.get("/ctof/{input}")
def ctof(input: float = 10):
    output = input * 1.8 + 32
    return {"celsius": input, "fahrenheit": output}

# fahrenheit --> celsius
@app.get("/ftoc/{input}")
def ftoc(input: float = 10):
    output = (input - 32) / 1.8
    return {"fahrenheit": input, "celsius": output}


# kilometers <--> miles

# kilometers --> miles
@app.get("/ktom/{input}")
def ktom(input: float):
    output = input * 0.621371
    return {"kilometers": input, "miles": output}

# miles --> kilometers
@app.get("/mtok/{input}")
def mtok(input: float):
    output = input / 0.621371
    return {"miles": input, "kilometers": output}