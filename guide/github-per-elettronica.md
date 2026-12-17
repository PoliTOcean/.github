# GitHub per l'elettronica — Guida passo passo

Questa guida accompagna la presentazione *GitHub per l'elettronica* e parte da zero: niente account GitHub, niente GitHub Desktop. Alla fine saprai:

1. preparare il tuo computer e il tuo account (si fa una volta sola);
2. creare la repo di una **scheda nuova** da `template_electronics`;
3. **esercitarti** portando su GitHub una **scheda già esistente** (migrazione da Dropbox), prima in una repo di prova e poi in quella vera;
4. fare il giro di una modifica e rivedere le pull request dei membri;
5. trovare render, BOM e file di produzione, e risolvere i problemi più comuni.

> **Tempo stimato:** setup 30 minuti · scheda nuova 10 minuti · esercitazione su una scheda esistente 1–2 ore.
>
> **Contatto per accessi e problemi con le Action:** Davide Colabella (admin GitHub di PoliTOcean).

> **Cosa fa il bot da solo (non devi farlo tu):** al primo push aggiunge il topic `electronics`,
> compila il nome della repo nel README; a ogni pull request **controlla la scheda** e, se trova un problema,
> ti scrive in italiano cosa sistemare; dopo ogni merge genera render, BOM e file di produzione.

---

## Indice

- Parte A — Setup iniziale (una volta sola)
- Parte B — Creare la repo di una scheda nuova
- Parte C — Esercitazione: portare su GitHub una scheda esistente
- Parte D — Il ciclo di una modifica e la revisione delle PR
- Parte E — Dove trovare i risultati
- Parte F — Problemi frequenti
- Appendice — Checklist da stampare

---

## Parte A — Setup iniziale (una volta sola)

### A1. Crea l'account GitHub

1. Vai su **https://github.com/signup**.
2. Inserisci l'email (personale o del Politecnico: scegline una che controlli spesso, perché gli inviti arrivano lì).
3. Scegli una password e uno **username** riconoscibile, tipo `nome-cognome`.
4. Completa la verifica e inserisci il **codice che ricevi via email**.
5. Piano: **Free**.

### A2. Attiva l'autenticazione a due fattori (2FA)

1. **Foto profilo → Settings → Password and authentication**.
2. **Enable two-factor authentication**, scansiona il QR code con un'app di autenticazione e inserisci il codice.
3. **Scarica e conserva i recovery codes**: se perdi il telefono sono l'unico modo per rientrare.

### A3. Entra nell'organizzazione PoliTOcean

1. Manda il tuo **username** a Davide Colabella (insieme a quelli dei tuoi membri).
2. Clicca **Join PoliTOcean** nell'email di invito (se non arriva: `https://github.com/orgs/PoliTOcean/invitation` da loggato).
3. Controlla di vedere il team **Electronics** in `https://github.com/orgs/PoliTOcean/teams`.
4. **Permesso di creare repo:** chiedi conferma a Davide Colabella che il tuo account possa creare repository nell'organizzazione.

> Senza invito accettato non puoi fare push sulle schede: è il primo controllo da fare se qualcosa non va.

### A4. Installa GitHub Desktop

1. Scarica da **https://desktop.github.com** (Windows o macOS) e installa.
2. *Linux:* usa Git da terminale oppure la versione della community (`shiftkey/desktop`).

### A5. Collega GitHub Desktop al tuo account

1. **Sign in to GitHub.com** → accedi nel browser → **Authorize desktop**.
2. In *Configure Git* conferma **nome** ed **email** (la stessa dell'account GitHub).
3. Se hai saltato la schermata: **Windows** `File → Options → Accounts / Git` · **macOS** `GitHub Desktop → Settings → Accounts / Git`.

### A6. Installa KiCad 10

1. Scarica **KiCad 10** da https://www.kicad.org/download/.
2. **Tutti sulla stessa versione:** un file salvato con una versione più nuova non si riapre con una più vecchia. Il bot ti avvisa se un PCB non è salvato con KiCad 10.

### ✅ Controllo di fine Parte A

- [ ] Account creato e 2FA attiva
- [ ] Invito a PoliTOcean accettato, sei nel team Electronics
- [ ] Puoi creare repo nell'organizzazione
- [ ] GitHub Desktop installato e collegato
- [ ] KiCad 10 installato

---

## Parte B — Creare la repo di una scheda nuova

Si parte **sempre** da `template_electronics`: contiene la struttura e il collegamento al bot.

### B1. Crea la repo dal template

1. Apri **https://github.com/PoliTOcean/template_electronics** → **Use this template → Create a new repository**.
2. Compila:
   - **Owner:** `PoliTOcean` (non il tuo account!). Se non compare, manca il permesso: vedi A3.4.
   - **Repository name:** `<rov>_<componente>_pcb`, es. `nereo_power_pcb`, `nereo_FC_pcb`. Se sbagli formato, il bot te lo segnala.
   - **Description:** una riga, es. *Scheda di potenza di Nereo*.
   - **Visibility:** **Private**.
3. **Create repository**.

### B2. Controlla che il bot abbia fatto il setup

1. Apri il tab **Actions** della repo: c'è una run *PCB outputs* partita da sola. Aspetta che finisca (1 minuto).
2. Cliccala e guarda il **riepilogo (Summary)**: deve dire ✅ *topic electronics*.
3. Se il riepilogo dice ⚠️ *Setup automatico non disponibile*, aggiungi il topic a mano come indicato e avvisa Davide Colabella.

> Non serve più toccare *Settings* né aggiungere il topic a mano: lo fa il bot, e lo rifà se qualcuno lo toglie.
>
> **Niente GitHub Pages:** con il piano Free dell'organizzazione le repo private non possono averlo. Render nel README, BOM interattiva negli artifact.

### B3. Clona la repo sul tuo computer

1. In GitHub Desktop: **File → Clone repository** → scheda **GitHub.com**, cerca il nome della repo.
2. **Local path:** una cartella **fuori** da Dropbox/OneDrive/Google Drive (es. `Documenti/GitHub/`).
3. **Clone**.

### B4. Crea il progetto KiCad e fai il primo push

1. **Current Branch → New Branch** → `feature/progetto-iniziale` → **Create Branch**.
2. Crea il progetto KiCad **direttamente dentro `hardware/`** (non in una sottocartella). Nome del file a piacere, es. `power.kicad_pro`.
3. Librerie solo di questa scheda in `hardware/lib/local/`, con percorsi che iniziano con `${KIPRJMOD}` (vedi C6).
4. In GitHub Desktop scrivi il **Summary** (es. *Progetto iniziale della scheda power*) → **Commit to feature/progetto-iniziale** → **Publish branch** → **Create Pull Request** → nel browser **Create pull request**.
5. Aspetta il controllo dell'Action:
   - **verde ✅** → **Merge pull request**;
   - **rosso ❌** → **Details**: in cima alla pagina il riepilogo dice cosa sistemare (vedi Parte F).
6. Dopo il merge il bot genera i render e li salva su `main`, e compila il nome della repo nel README.
7. In GitHub Desktop passa a `main` e fai **Fetch origin / Pull origin**.
8. Apri il `README.md` della repo su GitHub e clicca la matita ✏️: compila le parti tra `<…>` (funzione, ROV, firmware, connettori, responsabile) e cancella il riquadro iniziale. Salva con **Commit changes → Create a new branch… → Propose changes** e fai merge della PR.

### ✅ Controllo di fine Parte B

- [ ] Repo in PoliTOcean con nome `<rov>_<componente>_pcb`, **Private**
- [ ] Riepilogo della prima run: topic ✅
- [ ] Prima PR con Action verde e merge fatto
- [ ] Render visibili nel README, BOM interattiva negli artifact della run
- [ ] README compilato (parti tra `<…>`), riquadro iniziale cancellato

---

## Parte C — Esercitazione: portare su GitHub una scheda esistente

Facciamo **due giri**:

- **Giro 1 — prova:** una repo sandbox `sandbox_<tuonome>_pcb`, dove puoi sbagliare senza problemi.
- **Giro 2 — reale:** la stessa procedura sulla repo vera della scheda.

Esempio di scheda già migrata: **`nereo_FC_pcb`**.

### C0. Prima di iniziare

- Scegli una scheda che conosci bene (meglio se piccola).
- Avvisa Davide Colabella del nome della sandbox, così poi è facile archiviarla.

### C1. Trova l'ultima versione in Dropbox

1. Con chi ha disegnato la scheda, individua **la versione vera**: progetto, schematici, PCB, librerie, modelli 3D.
2. Se ci sono più "finale", "v2_OK", "(copy)": **decidete adesso quale è quella giusta**.
3. Copia quella cartella in un posto temporaneo (es. `Desktop/migrazione_<scheda>/`). Non lavorare dentro Dropbox.

### C2. Apri e salva in KiCad 10

1. Apri il `.kicad_pro` della copia con **KiCad 10**, apri schematico e PCB e **salva**.
2. Lancia **ERC** e **DRC** e annota gli errori che c'erano già.

### C3. Crea la repo dal template

Ripeti **B1–B3** (Giro 1: `sandbox_<tuonome>_pcb`; Giro 2: nome definitivo).

### C4. Crea un branch per la migrazione

**Current Branch → New Branch** → `migrazione/import-dropbox`.

### C5. Copia solo i sorgenti dentro `hardware/`

**Da copiare in `hardware/`** (direttamente, non in una sottocartella):

| File | Note |
| --- | --- |
| `.kicad_pro` | il progetto (**uno solo**) |
| `.kicad_sch` | **tutti**, compresi i sottofogli |
| `.kicad_pcb` | il PCB, stesso nome del `.kicad_pro` |
| `sym-lib-table`, `fp-lib-table` | le tabelle delle librerie di progetto |
| simboli, footprint, modelli 3D usati **solo** da questa scheda | in `hardware/lib/local/` |

**Da NON copiare** — se finiscono nella PR, il bot la blocca e ti dice quale file togliere:

| File | Perché |
| --- | --- |
| `*-backups/`, `*.lck`, `fp-info-cache`, `_autosave-*` | file temporanei di KiCad |
| `.kicad_prl` | impostazioni personali dell'editor |
| gerber, forature, zip, render, PDF vecchi | **li rigenera il bot** |
| copie tipo `(copy)`, `_old`, `_v2_OK` | creano solo confusione |

> Molti di questi GitHub Desktop non li mostra proprio (sono in `.gitignore`). Se ne vedi comunque qualcuno, **togli la spunta** prima del commit e cancellalo dalla cartella.

### C6. Sistema le librerie

È il passo più importante della migrazione.

1. **Componenti comuni:** usa quelli della libreria condivisa.
2. **Componenti usati solo da questa scheda:** in `hardware/lib/local/`.
3. In KiCad: **Preferences → Manage Symbol Libraries** e **Manage Footprint Libraries → Project Specific Libraries**. Ogni percorso deve iniziare con `${KIPRJMOD}`, es. `${KIPRJMOD}/lib/local/scheda.kicad_sym`. **Mai** `C:\Users\…` o percorsi Dropbox: il bot li riconosce e blocca la PR.
4. **Modelli 3D:** nel PCB, proprietà di un footprint → **3D Models**. Solo `${KIPRJMOD}/…` o le librerie di KiCad (`${KICAD10_3DMODEL_DIR}/…`). Il bot ti avvisa per ogni modello che non trova.
5. Se hai cambiato librerie: **Tools → Update Symbols from Library** (schematico) e **Tools → Update Footprints from Library** (PCB).
6. Rilancia **ERC** e **DRC** e confronta con C2.

> Un componente comune che manca nella libreria condivisa **non va copiato in `lib/local`** "per fare prima": segnalalo e aggiungilo con una PR sulla libreria.

### C7. Commit, push e pull request

1. Controlla l'elenco dei file in GitHub Desktop: solo sorgenti.
2. **Summary:** *Migrazione da Dropbox della scheda <nome>* → **Commit** → **Publish branch** → **Create Pull Request** → compila la traccia → **Create pull request**.

### C8. Controlla il risultato dell'Action

1. Nella PR, in fondo, aspetta che il controllo finisca.
2. **Rosso ❌:** **Details** → in cima c'è il riepilogo *Controlli della scheda* con l'elenco di cosa sistemare, file per file. Se il riepilogo è vuoto, l'errore è nella generazione: clicca lo step rosso e leggi le ultime righe del log.
3. **Verde ✅** (anche con avvisi ⚠️): **Details → Summary**, in fondo alla pagina **Artifacts → `pcb-outputs`**. Scaricalo, scompattalo e controlla:
   - `docs/img/3d.png`: tutti i modelli 3D presenti;
   - `outputs/bom/<progetto>-ibom.html` (BOM interattiva, si apre nel browser): valori e quantità giusti.
4. Correggi, nuovo commit sullo stesso branch, **Push origin**: l'Action riparte da sola.
5. Tutto verde e corretto: **Merge pull request**.

### C9. Esercitati sul ciclo dei membri (solo Giro 1)

- [ ] Una modifica piccola (es. sposta un componente) con branch, commit, PR, merge.
- [ ] Prova il **push rifiutato**: dopo un merge il bot fa un commit su `main`. Modifica qualcosa su `main` senza fare pull e prova a fare push: vedrai che serve prima **Pull origin**.
- [ ] Prova un **errore apposta**: aggiungi alla PR un file `.zip` e guarda come il bot lo segnala.
- [ ] Fai la **revisione** di una PR (anche tua) come in D2.

### C10. Chiudi Dropbox (solo Giro 2)

1. Con la repo reale verde, render completo e BOM corretta, **archivia la cartella Dropbox** (es. `ARCHIVIO_non_usare_<scheda>`).
2. Avvisa il team: **da ora la scheda vive solo su GitHub.**
3. Chiedi a Davide Colabella di archiviare la sandbox.

---

## Parte D — Il ciclo di una modifica e la revisione delle PR

### D1. Il giro di una modifica

| # | Passo | In GitHub Desktop |
| --- | --- | --- |
| 1 | **Pull** | Su `main`: **Fetch origin**, poi **Pull origin** se compare |
| 2 | **Branch** | **Current Branch → New Branch** · `fix/…` o `feature/…` |
| 3 | **Modifica in KiCad** | Schematico e PCB come sempre |
| 4 | **Commit e push** | Spunta i file, *Summary*, **Commit to …**, **Push origin** / **Publish branch** |
| 5 | **Pull request** | **Create Pull Request**: cosa e perché. Il bot controlla da solo |
| 6 | **Revisione e merge** | Lo fa il responsabile |

**Due regole d'oro:**

- **Sempre pull per primo:** dopo ogni merge il bot fa un commit con render e BOM.
- **Niente push diretti su `main`:** tutto passa da una pull request.

**Una persona per volta sullo stesso `.kicad_pcb`:** i file KiCad non si fondono se modificati in parallelo.

### D2. Come rivedere una pull request

1. Apri la PR (notifica o tab **Pull requests**).
2. Leggi la **descrizione**: cosa è cambiato e perché.
3. Controlli in fondo: **verde** obbligatorio. Rosso = niente merge. Leggi anche gli avvisi ⚠️ nel riepilogo.
4. **Details → Summary → Artifacts → `pcb-outputs`**: guarda render e BOM. È il modo più veloce per capire la modifica.
5. **Files changed**: il bot blocca già backup, gerber e modifiche a mano in `docs/`; tu controlla che i file cambiati abbiano senso.
6. **Review changes → Approve** e **Merge pull request**, oppure **Request changes** con un commento.
7. Dopo il merge: **Delete branch**.

---

## Parte E — Dove trovare i risultati

| Cosa | Dove | Note |
| --- | --- | --- |
| **Stato del lavoro** | Tab **Actions** | Verde = ok, rossa = apri il riepilogo |
| **Render** | Pagina principale della repo (README) | Aggiornati dal bot dopo ogni merge |
| **BOM interattiva** | Run dell'Action → **Artifacts → `pcb-outputs`** → `outputs/bom/*-ibom.html` | File HTML: si apre nel browser, anche offline |
| **Gerber, forature, PDF schema** | Run dell'Action → **Artifacts → `pcb-outputs`** | Cartella `outputs/gerbers`, zip pronto per il produttore |
| **Modello 3D STEP** (per la meccanica) | Run dell'Action → **Artifacts → `pcb-outputs`** → `outputs/3d/` | Da importare in CAD meccanico (SolidWorks, Fusion, FreeCAD…) |
| **Versione da ordinare** | **Releases → Draft a new release** | Crea un tag (es. `v1.0`) e aggiungi una riga alla tabella *Revisioni* del README |

**Tutte le schede del team:** cerca su GitHub `org:PoliTOcean topic:electronics`.

---

## Parte F — Problemi frequenti

Quasi sempre il **riepilogo della run** (Actions → run → Summary) dice già cosa fare. Qui i casi più comuni:

| Messaggio del bot / sintomo | Cosa fare |
| --- | --- |
| *Questo file non va caricato (…)* | Cancella il file dalla cartella, nuovo commit, Push origin |
| *Progetto KiCad fuori posto* / *più progetti KiCad* | Un solo `.kicad_pro`, direttamente in `hardware/` |
| *La libreria '…' usa il percorso 'C:\…'* | Correggi la tabella librerie con `${KIPRJMOD}/lib/local/…` (C6) |
| *La libreria punta a '…', ma il file non è nella repo* | Copia il file della libreria in `hardware/lib/local/` |
| *Modello 3D non trovato* / render senza 3D | Metti il modello in `hardware/lib/local/` e usa `${KIPRJMOD}` |
| *Il PCB non è stato salvato con KiCad 10* | Apri con KiCad 10, salva schematico e PCB, commit |
| *Questa PR modifica file in docs/* | `docs/` la aggiorna il bot: in GitHub Desktop tasto destro → **Discard changes**, poi **Pull origin** |
| *Il nome … non segue il formato* | **Settings → General → Repository name** |
| *Setup automatico non disponibile* | Fai i passi elencati nel riepilogo e avvisa Davide Colabella |
| Push rifiutato | Il bot ha fatto un commit prima di te: **Pull origin**, poi **Push origin** |
| File che non si aprono | Tutti su KiCad 10 |
| Non vedo PoliTOcean come *Owner* | Manca il permesso di creare repo: Davide Colabella |
| I membri non riescono a fare push | Invito non accettato (A3) |
| Action rossa senza messaggi nel riepilogo | Clicca lo step rosso e leggi le ultime righe del log |

**Non si risolve?** Manda a Davide Colabella il **link alla run** e uno **screenshot** dell'errore.

---

## Appendice — Checklist da stampare

### Nuova repo (scheda nuova o migrata)

- [ ] *Use this template* da `template_electronics`, owner **PoliTOcean**, **Private**
- [ ] Nome `<rov>_<componente>_pcb`
- [ ] Prima run: topic ✅ nel riepilogo
- [ ] Clonata con GitHub Desktop, fuori da Dropbox
- [ ] Un solo progetto, direttamente in `hardware/`, percorsi con `${KIPRJMOD}`
- [ ] Prima PR con **Action verde**, render completo, BOM corretta
- [ ] README compilato (parti tra `<…>`), riquadro iniziale cancellato
- [ ] (Solo migrazione) cartella Dropbox **archiviata** e team avvisato

### Le 7 regole operative

1. Sempre **pull** prima di aprire KiCad
2. **Un branch** per ogni modifica
3. **Mai push diretti** su `main`
4. **Merge solo con l'Action verde**
5. Tutti su **KiCad 10**
6. Modelli 3D e librerie **nella repo o nella libreria condivisa**, sempre con `${KIPRJMOD}`
7. Se l'Action è rossa, **leggi il riepilogo**: ti dice cosa fare
