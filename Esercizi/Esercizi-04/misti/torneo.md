## torneo.py

La scuola organizza ogni anno un torneo sportivo tra le classi. Gli insegnanti di Educazione Fisica registrano a mano i risultati di ogni partita e perdono molto tempo a compilare la classifica. Si scriva un programma per automatizzare la procedura.

Ogni **risultato** è un dizionario con tre chiavi:
- `"squadra"`: nome della squadra
- `"punti"`: punti ottenuti dalla partita (compreso fra 0 e 100)
- `"disciplina"`: una tra `"calcio"`, `"basket"`, `"pallavolo"`
- `"bonus"`: è `True` se il bonus è già sttao assegnato, `False` alrimenti.
Tutti i risultati sono raccolti in una lista.

Si scriva un **programma a menu** che permetta di svolgere le seguenti operazioni:

#### 1. Registrare un risultato

Il programma deve chiedere quanti risultati l'utente desidera inserire (`n`) e poi avviare l'inserimento di `n` risultati nella lista.

- Un risultato con punti aventi valori non ammessi deve essere segnalato all'utente e chiesto nuovamente.
- Anche una disciplina diversa da quelle previste deve essere segnalata e richiesta nuovamente.
- Inizialmente il bonus ha sempre valore `False`.

#### 2. Applicare il bonus

Ogni risultato riceve un bonus e viene perciò maggiorato come segue:

- Bonus del 10% se la partita ha fruttato più di 50 punti;
- Bonus del 5% se la disciplina è `"pallavolo"`.

I due bonus **non si sommano**: quando ne spettano due, vale solo quello **più vantaggioso**.

Dopo aver applicato la maggiorazione, si ricordi di impostare a `True` il valore di `"bonus"`

#### 3. Totale di ogni squadra

Partendo dai punteggi finali, ricavare un dizionario che associ al nome di **ciascuna squadra** la **somma di tutti i suoi punteggi**.

#### 4. Squadre qualificate

L'utente digita da tastiera una **soglia di qualificazione**. Il programma produce due elenchi di coppie *(nome squadra, totale)* che comprendono rispettivamente le squadre qualificate e le squadre escluse.
