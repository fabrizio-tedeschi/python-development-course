## festival.py

Gli organizzatori di un festival musicale hanno distribuito ai visitatori un braccialetto elettronico con cui pagare tutto dentro l'area dell'evento. A fine giornata ottengono l'elenco di tutti i pagamenti effettuati. Vi chiedono di scrivere un programma che li elabori, calcoli quanto è stato davvero incassato dopo le agevolazioni e individui i visitatori che hanno speso di più, per mandare loro un omaggio.

Inizialmente i pagamenti sono raccolti in una **lista di tuple**. Ogni tupla ha la seguente forma:

```
(nome_visitatore, importo, area)
```

Scrivere un programma che esegua le seguenti operazioni:

#### 1. Registrazione dei i pagamenti

Il programma genera una lista di 10 tuple nel seguente modo:
- Il nome di ogni visitatore viene chiesto in input all'utente controllando che non sia una stringa vuota e trasformandolo tutto in minuscolo.
- L'importo viene calcolato casualmente come numero decimale fra 0 e 150 0(arrotondato a due cifre decimali)
- L'area viene scelta casualmente fra `["ristoro", "concerti", "merch"]`

#### 2. Calcolo dell'incasso 

Per ogni pagamento calcolare e stampare l'importo effettivamente incassato, applicando una riduzione come descritto di seguito:

- Riduzione del 10% se l'importo supera 80 €;
- Riduzione del 5% se l'area è `"merch"`.

Le due riduzioni **non si sommano**: quando spettano entrambe, si applica solo quella **più bassa**.

Salvare inoltre in una variabile `"incasso_totale"` la somma di tutti gli importi effettivamente incassati appena calcolati e stamparla.

#### 3. Riepilogo per area

All'interno di un dizionario chiamato `riepilogo_aree` inserire la somma degli importi spesi per ciascuna area. Le chiavi sono i nomi delle varie aree, i valori sono le somnme dei rispettivi importi per ciascuna area.

Stampare il dizionario.

#### 4. Riepilogo per visitatore 

Costruire un dizionario chiamato `riepilogo_visitatori` che associ a ciascun visitatore la somma di tutti i suoi importi spesi.

Stampare il dizioanrio.

#### 5. Visitatori da premiare

L'utente digita una **soglia** da tastiera (forzare che sia positiva). 

Sfruttando il dizionario `riepilogo_visitatori` creato al punto precedente, il programma produce una lista contenente i nomi dei soli visitatori che hanno una somma di importi spesi superiore alla soglia.

