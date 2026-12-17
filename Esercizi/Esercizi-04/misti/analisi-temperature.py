def medie_giornaliere(temperature):
    print("Medie giornaliere:")
    for giorno, temps in temperature.items():
        media = round(sum(temps)/len(temps) ,2)
        print(giorno, media, "°C")

def massime_minime(temperature):
    print("Minime e massime giornaliere (min, max):")
    for giorno, temps in temperature.items():
        t = (min(temps), max(temps))
        print(giorno, t)

def massima_giorno(temperature):
    giorno_max = "lunedi"
    temp_max = temperature["lunedi"][0]
    for giorno, temps in temperature.items():
        if max(temps) > temp_max:
            temp_max = max(temps)
            giorno_max = giorno
    print("Giorno con temperatura massima:", giorno_max.upper())

registrazioni = {
    "lunedi": [12, 15, 14, 11],
    "martedi": [10, 13, 16],
    "mercoledi": [9, 12, 12, 10, 8],
    "giovedi": [-2, 18, 5],
    "venerdi": [1, 0, 1],
    "sabato": [15],
    "domenica": [8, 12, 6, -5],
}

medie_giornaliere(registrazioni)
print()
massime_minime(registrazioni)
print()
massima_giorno(registrazioni)