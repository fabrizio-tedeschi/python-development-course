# Esercizi con strutture dati miste

### posizioni-estremi.py
 
Chiedere in input all'utente un valore `n` e successivamente `n` numeri interi, inserendoli in una lista.
 
Costruire e stampare una tupla `(minimo, indice_minimo, massimo, indice_massimo)`. In caso di valori ripetuti considerare la prima occorrenza.
 
Per esempio con la lista `[4, 9, 1, 9, 3]` si otterrà `(1, 2, 9, 1)`.

### esami.py
 
Si consideri la seguente lista di tuple che contiene gli esami sostenuti da uno studente:
 
```python
esami = [("analisi", 27), ("fisica", 18), ("informatica", 30), ("algebra", 24)]
```
 
Stampare, nell'ordine:
- Il nome dell'esame con il voto più alto
- La media dei voti

### anagrafica.py
 
Chiedere in input all'utente un valore `n` e successivamente, per `n` volte, nome ed età di una persona. Memorizzare ogni persona come tupla `(nome, età)` all'interno di una lista.
 
Stampare successivamente:
 
- Nome e età della persona più giovane
- L'età media

### punti-casuali.py
 
Riempire una lista con 8 punti, ciascuno rappresentato da una tupla `(x, y)` con coordinate intere random comprese fra -10 e 10.
 
Stampare successivamente:
 
- L'elenco dei punti
- I soli punti che si trovano nel primo quadrante, cioè con `x` e `y` entrambe positive

### magazzino.py
 
Si consideri la seguente lista di tuple:
 
```python
magazzino = [("viti", 120, 0.05), ("bulloni", 4, 0.20), ("chiodi", 300, 0.02), ("rondelle", 3, 0.10)]
```
 
Stampare successivamente:
 
- Il valore totale del magazzino, cioè la somma di quantità per prezzo di ogni prodotto
- I soli nomi dei prodotti con quantità inferiore a 5

### ordini.py

Data la seguente lista di ordini:

```python
ordini = [
    {"id": 1, "cliente": "Marco", "spesa": 250, "pagato": True},
    {"id": 2, "cliente": "Anna", "spesa": 120, "pagato": False},
    {"id": 3, "cliente": "Marco", "spesa": 75, "pagato": True},
    {"id": 4, "cliente": "Luca", "spesa": 310, "pagato": False},
    {"id": 5, "cliente": "Anna", "spesa": 90, "pagato": True}
]
```

Scrivere un programma che:
1. Calcola e stampa il totale delle spese
2. Crea un dictionary `spese` con i nomi di ogni cliente come chiavi e il totale della spesa per ciascun cliente come valori
3. Crea una nuova lista `nonpagati` e ci inserisce solamente i dictionary degli ordini non pagati (ossia gli ordini che hanno `"pagato"==False`)

Per il punto 2 si vuole ottenere un dictioanry come quello che segue:

```python
{
    "Marco": 325,
    "Anna": 210,
    "Luca": 310
}
```

Per il punto 3 si vuole ottenere una lista come quella che segue:

```python
nonpagati = [
    {"id": 2, "cliente": "Anna", "spesa": 120, "pagato": False},
    {"id": 4, "cliente": "Luca", "spesa": 310, "pagato": False},
]
```

### registro-elettronico.py

Si consideri la seguente struttura dati:

```python
studenti = [
    {"nome": "Anna", "voti": [8, 7, 9]},
    {"nome": "Luca", "voti": [5, 6, 4]},
    {"nome": "Sara", "voti": [10, 9, 9]},
]
```

Definire e chiamare le seguenti funzioni:
* `voti_massimi`: accetta la lista `studenti` e stampa il nome di ciascuno studente seguito dal suo voto massimo.
* `medie_studenti`: accetta la lista `studenti` e stampa il nome di ciascuno studente seguito dalla media dei suoi voti.
* `voti_suff`: accetta la lista `studenti` e stampa il nome di ciascuno studente seguito da quanti voti sufficienti ha ottenuto.

### ufficio-istat.py

Si consideri la seguente struttura dati usata dall'ufficio di statistica ISTAT:

```python
persone = [
    {"Nome": "Mario", "Cognome": "Rossi", "Anni": 15, "Altezza": 175},
    {"Nome": "Luigi", "Cognome": "Verdi", "Anni": 23, "Altezza": 168},
    {"Nome": "Anna", "Cognome": "Bianchi", "Anni": 56, "Altezza": 181},
    {"Nome": "Luisa", "Cognome": "Rinaldi", "Anni": 16, "Altezza": 157},
    {"Nome": "Stefano", "Cognome": "Baruzzi", "Anni": 12, "Altezza": 178},
    {"Nome": "Maria", "Cognome": "Callas", "Anni": 35, "Altezza": 190}        
]
```

Definire e chiamare le seguenti funzioni stampando eventuali valori di ritorno:
* `dati_maggiorenni`: accetta l'elenco `persone` e stampa tutti i dati (sottoforma di dictionary) delle sole persone maggiorenni.
* `persone_alte`: accetta l'elenco `persone` e una `soglia` stampa tutti i dati (sottoforma di dictionary) delle sole persone più alte della `soglia`.
* `somma_anni`: accetta l'elenco `persone` e restituisce la somma degli anni delle sole persone minorenni.

### analisi-temperature.py

Si consideri la seguente struttura dati:

```python
temperature = {
    "lunedi": [12, 15, 14, 11],
    "martedi": [10, 13, 16],
    "mercoledi": [9, 12, 12, 10, 8],
    "giovedi": [-2, 18, 5],
    "venerdi": [1, 0, 1],
    "sabato": [15],
    "domenica": [8, 12, 6, -5],
}
```

* `medie_giornaliere`: accetta i dati contenuti in `temperature` e, per ogni giorno, stampa il nome del giorno e la media delle sue temperature.
* `massime_minime`: accetta i dati contenuti in `temperature` e, per ogni giorno, stampa la temperatura massima e la temperatura minima registrate (sottoforma di tupla).
* `massima_giorno`: accetta i dati contenuti in `temperature` e stampa il nome del giorno in cui si è registrata la temperatura più alta.

## Programmi a menu strutturati

### torneo.py

Si veda il testo dell'esercizio al file [torneo.md](./torneo.md)

### festival.py

Si veda il testo dell'esercizio al file [festival.md](./festival.md)

### ristorante.py

Si veda il testo dell'esercizio al file [ristorante.md](./ristorante.md)