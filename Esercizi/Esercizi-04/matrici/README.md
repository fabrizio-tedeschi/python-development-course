# Esercizi su matrici

## Creazione e stampa

### crea-matrice.py

Chiedere in input i valori `R` e `C` forzando che siano positivi. Chiedere poi all'utente, uno alla volta, gli `R x C` valori interi e costruisce la matrice `M` come lista di liste. Al termine, stampare la matrice una riga per volta.

Esempio con R = 2, C = 3 e input 1 2 3 4 5 6:
```
M:
[1, 2, 3]
[4, 5, 6]
```

### inizializzazioni.py

Chiedere in input i valori `R` e `C` forzando che siano positivi. Successivamente creare e stampare:
* Una matrice `Z` di dimensioni `R x C` con tutti gli elementi uguali a `0`;
* Una matrice `U` di dimensioni `R x C` con tutti gli elementi uguali a `1`.
* Una matrice `R` di dimensioni `R x C` in cui ogni elemento viene calcolato casualmente fra 0 e 10.

### scacchiera.py

Chiedere in input i valori `R` e `C` forzando che siano positivi. Successivamente creare una matrice `S` in cui gli elementi sono disposti a scacchiera come nell'esempio seguente.
 
Esempio con R = 3, C = 4:
```
S:
[1, 0, 1, 0]
[0, 1, 0, 1]
[1, 0, 1, 0]
```

## Operazioni su righe e colonne

### somma-righe.py

Chiedere in input i valori `R` e `C` forzando che siano positivi e generare la matrice `M` con valori casuali fra 1 e 20. Stampare la matrice e stampare poi la somma degli elementi di **ciascuna sua riga**.
 
Esempio con `M = [[1, 2, 3], [4, 5, 6]]`:
```
Riga 0: 6
Riga 1: 15
```

### somma-colonne.py

Chiedere in input i valori `R` e `C` forzando che siano positivi e chiedere in input i valori di una matrice `M`. Stampare la matrice e successivamente stampare la somma degli elementi di **ciascuna sua colonna**.
 
Esempio con `M = [[1, 2, 3], [4, 5, 6]]`:
```
Colonna 0: 5
Colonna 1: 7
Colonna 2: 9
```

### minimi.py

Chiedere in input i valori `R` e `C` forzando che siano positivi e generare la matrice `M` con valori casuali fra 1 e 20. Stampare la matrice e succesivamente stampare:
- Il valore minimo di ogni riga
- Il valore minimo di ogni colonna
 
Esempio con `M = [[3,6,1], [2,4,5]]`:
```
Minimo riga 1: 1
Minimo riga 2: 2

Minimo colonna 1: 2
Minimo colonna 2: 4
Minimo colonna 3: 1
```

### maxmin_globali.py

Chiedere in input i valori `R` e `C` forzando che siano positivi e chiedere in input i valori di una matrice `M`. Stampare la matrice e successivamente stampare il valore massimo e il valore minimo dell'intera matrice, indicando per ciascuno la posizione con la notazione `(riga, colonna)`.

**NB**: in caso di valori minimi/massimi doppi considerare valida la prima occorrenza trovata.
 
*Esempio con* `M = [[3, 8, 1], [9, 2, 9]]`*:*
```
Massimo: 9 in posizione (1, 0)
Minimo: 1 in posizione (0, 2)
```

## Utilizzo degli indici

### matrice_identita.py

Chiedere in input i valori `R` e `C` forzando che siano positivi e uguali. Creare la **matrice identità**, cioè una matrice avente valori `1` sulla diagonale principale e `0` altrove. Stamparla.

### somma_diagonale.py

Data una matrice quadrata 5x5 inizializzata con valori casuali fra 10 e 50:
- Si stampi la matrice
- Si stampi la somma degli elementi della diagonale principale
- Si stampi il massimo fra gli elementi della diagonale principale

### triangolo_superiore.py

Inizializzare una matrice quadrata `M` di dimensione 3x3 con valori a piacere. Stampare la somma degli elementi che si trovano sopra la diagonale principale (cioè quelli con indice `j > i`).

## Operazioni fra matrici

### moltiplica_scalare.py

Data una matrice `M` di dimensione 5x5 inizializzarla con valori casuali fra 0 e 9 e poi stamparla. Chiedere in input un intero `k` e moltiplicare ciascuno dei suoi valori per `k`. Stampare nuovamente `M`.

### moltiplica_scalare_pro.py

Data una matrice `M` di dimensione 5x5 inizializzarla con valori casuali fra 0 e 9. Chiedere in input un intero `k` e costruire una **nuova matrice** `P` con `P[i][j] = k * M[i][j]`. Stampare `M` e `P` e verificare che `M` non sia stata modificata.

### somma_matrici.py

Leggere da input due matrici `A` e `B`, entrambe di dimensioni `R x C` scelte da utente. Costruire la matrice `S = A + B` in cui ogni elemento di `S` è dato dalla somma dei corrispondenti elementi di `A` e `B`
 
Esempio:
```
A:          B:
[1, 2]      [10, 20]
[3, 4]      [30, 40]

S:
[11, 22]
[33, 44]
```

## Esercizi generici

### trasposta.py

Si dice **matrice trasposta** di `M`, la matrice `T` che ha per righe le colonne di `M` (oppure che ha per colonne le righe di `M`).

Chiedere in input i valori `R` e `C` forzando che siano positivi e generare la matrice `M` con valori casuali fra 1 e 20. A partire da `M` creare la sua trasposta `T`. Stampare le matrici `M` e `T`.
 
*Esempio:*
```
M:
[1, 2, 3]
[4, 5, 6]

T:
[1, 4]
[2, 5]
[3, 6]
```

### speciali.py

Chiedere in input i valori `R` e `C` forzando che siano positivi e chiedere in input i valori di una matrice `M`. Stampare quante sono le righe e colonne speciali ovvero:
- Il numero di righe i cui elementi sono **tutti pari**;
- Il numero di colonne che contengono **almeno uno zero**.

### ricerca.py

Chiedere in input i valori `R` e `C` forzando che siano positivi e generare la matrice `M` con valori casuali fra 1 e 50. Stampare la matrice.

Successivamente chiedere in input un valore `x`. Stampare tutte le posizioni `(riga, colonna)` in cui compare `x`, oppure il messaggio `Valore non presente` se non compare mai.