## ristorante.py

Siete i programmatori di un ristorante che effettua consegne a domicilio. Il titolare vuole automatizzare l'analisi degli ordini della settimana per calcolare il conto scontato di ogni ordine e individuare i **"clienti abituali"**, cioè quelli che hanno speso di più.

Gli ordini sono memorizzati in una **lista di dizionari**. Ogni dizionario rappresenta un ordine. Ogni ordine ha:
- Un `"ID"` numerico progressivo
- Un `"cliente"` (stringa tutta minuscola)
- Un `"importo"` (valore decimale positivo)
- Una `"categaoria"` (scelta fra `"pizze"`, `"bevande"`, `"dolci"`).

Scrivere un **programma a menu** che permetta di gestire le seguenti operazioni.

#### 1. Inserimento ordini

Il programma chiede all'utente il numero `n` (forzare che sia positivo) di ordini che desidera inserire e successivamente avvia l'inserimento di `n` ordini nella lista.

Per ogni ordine:
- L'ID dell'ordine è un numero progressivo generato automaticamente dal sistema.
- Il nome del cliente non può essere una stringa vuota
- L'importo non può essere negativo o nullo
- La categoria viene scelta casualmente fra quelle possibili

In caso l'utente inserisca valori errati essi vengono chiesti nuovamente.

#### 2. Calcolo dello sconto

Per ogni ordine calcolare e stampare l'ID e il conto netto (dopo lo sconto) secondo queste regole:

- Sconto del 5% se la categoria è `"dolci"`.
- Sconto del 10% se l'importo è maggiore di 50 €.

Gli sconti **non sono cumulabili**: se valgono entrambi, si applica **solo il più alto**.

#### 3. Riepilogo per cliente

Creare e stampare un dizionario in cui:

- Le chiavi sono i nomi dei vari clienti
- I valori sono la somma totale degli importi spesi da quel cliente

#### 4. Ricerca dei clienti abituali

Sfruttando il dizionario creato nel punto precedente, chiedere all'utente una **soglia** (forzare che sia positiva).

Creare una **lista di tuple** del tipo `(nome, totale)` contenente solo i clienti che hanno speso più della soglia.

Stampare la lista.