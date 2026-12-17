def dati_maggiorenni(lista):
    print("Dati persone maggiorenni:")
    for p in persone:
        if p["Anni"] >= 18:
            print(p)

def persone_alte(lista, soglia):
    print(f"Dati persone piu alte di {soglia} m:")
    for p in persone:
        if p["Altezza"] >= soglia:
            print(p)


def somma_anni(lista):
    somma = 0
    for p in persone:
        if p["Anni"] < 18:
            somma += p["Anni"]
    return somma

persone = [
    {"Nome": "Mario", "Cognome": "Rossi", "Anni": 15, "Altezza": 175},
    {"Nome": "Luigi", "Cognome": "Verdi", "Anni": 23, "Altezza": 168},
    {"Nome": "Anna", "Cognome": "Bianchi", "Anni": 56, "Altezza": 181},
    {"Nome": "Luisa", "Cognome": "Rinaldi", "Anni": 16, "Altezza": 157},
    {"Nome": "Stefano", "Cognome": "Baruzzi", "Anni": 12, "Altezza": 178},
    {"Nome": "Maria", "Cognome": "Callas", "Anni": 35, "Altezza": 190}        
]

dati_maggiorenni(persone)
print()
persone_alte(persone, 1.80)
print()
somma = somma_anni(persone)
print("Somma anni maggiorenni:", somma)