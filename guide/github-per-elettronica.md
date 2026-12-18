# GitHub per l'elettronica: guida passo passo

Questa guida accompagna la presentazione *GitHub per l'elettronica* e parte da zero, senza account GitHub e senza GitHub Desktop. Ti porta a:

1. preparare computer e account (una volta sola);
2. creare la repo di una scheda nuova da `template_electronics`;
3. portare su GitHub una scheda che oggi sta su Dropbox, prima in una repo di prova e poi in quella vera;
4. fare il giro di una modifica e rivedere le pull request dei membri;
5. trovare render, BOM e file di produzione, e sistemare i problemi più comuni.

> Tempi indicativi: 30 minuti per il setup, 10 per una scheda nuova, 1–2 ore per migrare una scheda esistente.
>
> Per accessi e problemi con le Action scrivi a Davide Colabella, admin GitHub di PoliTOcean.

> Alcune cose le fa il bot. Entro un quarto d'ora dalla creazione aggiunge il topic `electronics`, e al primo merge scrive il nome della repo nel README. A ogni pull request controlla la scheda e, se trova un problema, ti spiega in italiano cosa sistemare. Dopo ogni merge genera render, BOM e file di produzione.

---

## Indice

- Parte A. Setup iniziale (una volta sola)
- Parte B. Creare la repo di una scheda nuova
- Parte C. Esercitazione: portare su GitHub una scheda esistente
- Parte D. Il giro di una modifica e la revisione delle PR
- Parte E. Dove trovare i risultati
- Parte F. Problemi frequenti
- Appendice. Checklist da stampare

---

## Parte A. Setup iniziale (una volta sola)

### A1. Crea l'account GitHub

1. Vai su https://github.com/signup.
2. Inserisci un'email che controlli spesso (personale o del Politecnico): gli inviti arrivano lì.
3. Scegli password e username. Lo username lo vedono tutti, quindi meglio qualcosa come `nome-cognome`.
4. Completa la verifica e inserisci il codice che ti arriva via email.
5. Come piano basta il Free.

### A2. Attiva l'autenticazione a due fattori (2FA)

1. Clicca la foto profilo in alto a destra, poi **Settings → Password and authentication**.
2. Clicca **Enable two-factor authentication**, scansiona il QR code con un'app di autenticazione (Google Authenticator, Microsoft Authenticator, 1Password…) e inserisci il codice.
3. Scarica i recovery codes e tienili in un posto sicuro. Se perdi il telefono, sono l'unico modo per rientrare.

### A3. Entra nell'organizzazione PoliTOcean

1. Manda il tuo username a Davide Colabella, insieme a quelli dei tuoi membri se li hai già.
2. Nell'email di invito clicca **Join PoliTOcean**. Se l'email non arriva, apri `https://github.com/orgs/PoliTOcean/invitation` da loggato.
3. Apri `https://github.com/orgs/PoliTOcean/teams` e controlla di vedere il team Electronics.
4. Per la Parte B devi poter creare repository nell'organizzazione: chiedi a Davide Colabella di confermarti il permesso.

> Se qualcosa non va, controlla prima l'invito: senza invito accettato non puoi fare push sulle schede.

### A4. Installa GitHub Desktop

1. Scarica GitHub Desktop da https://desktop.github.com (Windows o macOS) e installalo.
2. Su Linux non c'è una versione ufficiale: usa Git da terminale oppure la versione della community (`shiftkey/desktop`).

### A5. Collega GitHub Desktop al tuo account

1. Al primo avvio clicca **Sign in to GitHub.com**, accedi nel browser e clicca **Authorize desktop**.
2. Nella schermata *Configure Git* conferma nome ed email. Usa la stessa email dell'account GitHub: è quella che compare nei commit.
3. Se hai saltato la schermata, la trovi in `File → Options → Accounts / Git` su Windows e in `GitHub Desktop → Settings → Accounts / Git` su macOS.

### A6. Installa KiCad 10

1. Scarica KiCad 10 da https://www.kicad.org/download/.
2. Dovete usare tutti la stessa versione, perché un file salvato con una versione più nuova non si riapre con una più vecchia. Se un PCB non è salvato con KiCad 10, il bot ti avvisa.

### Controllo di fine Parte A

- [ ] Account creato e 2FA attiva
- [ ] Invito a PoliTOcean accettato, sei nel team Electronics
- [ ] Puoi creare repo nell'organizzazione
- [ ] GitHub Desktop installato e collegato
- [ ] KiCad 10 installato

---

## Parte B. Creare la repo di una scheda nuova

Si parte sempre da `template_electronics`, che contiene la struttura delle cartelle e il collegamento al bot.

### B1. Crea la repo dal template

1. Apri https://github.com/PoliTOcean/template_electronics e clicca **Use this template → Create a new repository**.
2. Compila i campi:
   - **Owner:** `PoliTOcean`, non il tuo account personale. Se PoliTOcean non compare, ti manca il permesso (A3, punto 4).
   - **Repository name:** `<rov>_<componente>_pcb`, per esempio `nereo_power_pcb` o `nereo_FC_pcb`. Se sbagli formato, il bot te lo segnala.
   - **Description:** una riga, per esempio *Scheda di potenza di Nereo*.
   - **Visibility:** Private.
3. Clicca **Create repository**.

### B2. Aspetta il topic

Il topic `electronics` lo aggiunge il bot entro un quarto d'ora dalla creazione: lo vedi nella colonna *About*, a destra nella pagina della repo. Se dopo mezz'ora non c'è ancora, avvisa Davide Colabella.

Puoi andare avanti con B3 senza aspettare.

> Non devi toccare *Settings* né aggiungere il topic a mano. Se qualcuno lo toglie, il bot lo rimette.
>
> Le schede non hanno GitHub Pages: con il piano Free dell'organizzazione le repo private non possono usarlo. I render li vedi nel README, la BOM interattiva la scarichi dagli artifact della run.

### B3. Clona la repo sul tuo computer

1. In GitHub Desktop: **File → Clone repository**, scheda **GitHub.com**, cerca il nome della repo.
2. Come **Local path** scegli una cartella fuori da Dropbox, OneDrive o Google Drive (per esempio `Documenti/GitHub/`). Le cartelle sincronizzate vanno in conflitto con Git.
3. Clicca **Clone**.

### B4. Crea il progetto KiCad e fai il primo push

1. Clicca **Current Branch → New Branch**, chiamalo `feature/progetto-iniziale` e clicca **Create Branch**.
2. Crea il progetto KiCad direttamente dentro `hardware/`, non in una sottocartella. Il nome del file è libero, per esempio `power.kicad_pro`.

   Unica eccezione: le varianti della stessa scheda (per esempio la versione USB e quella Ethernet). In quel caso ogni variante ha la sua cartella, `hardware/<variante>/`, con dentro il suo progetto, e la libreria resta una sola in `hardware/lib/local/` (nelle tabelle delle librerie diventa `${KIPRJMOD}/../lib/local/...`). Il bot fa render e file di produzione per ogni variante; nel README finiscono quelli della prima in ordine alfabetico.
3. Metti le librerie usate solo da questa scheda in `hardware/lib/local/`, con percorsi che iniziano con `${KIPRJMOD}` (vedi C6).
4. In GitHub Desktop scrivi un messaggio nel campo **Summary** (per esempio *Progetto iniziale della scheda power*) e clicca **Commit to feature/progetto-iniziale**. Poi **Publish branch**, **Create Pull Request** e, nel browser, **Create pull request**.
5. Aspetta che finisca il controllo dell'Action, in fondo alla PR:
   - se è verde, clicca **Merge pull request**;
   - se è rosso, clicca **Details**: il riepilogo in cima alla pagina dice cosa sistemare (vedi anche la Parte F).
6. Dopo il merge il bot genera i render, li salva su `main` e scrive il nome della repo nel README.
7. In GitHub Desktop passa a `main` e clicca **Fetch origin**, poi **Pull origin**.
8. Su GitHub apri il `README.md` della repo e clicca la matita ✏️. Compila le parti tra `<…>` (funzione, ROV, firmware, connettori, responsabile) e cancella il riquadro iniziale. Salva con **Commit changes → Create a new branch… → Propose changes** e fai merge della PR che si apre.

### Controllo di fine Parte B

- [ ] Repo in PoliTOcean, privata, con nome `<rov>_<componente>_pcb`
- [ ] Topic `electronics` presente
- [ ] Prima PR con Action verde e merge fatto
- [ ] Render visibili nel README, BOM interattiva negli artifact della run
- [ ] README compilato (parti tra `<…>`) e riquadro iniziale cancellato

---

## Parte C. Esercitazione: portare su GitHub una scheda esistente

Per imparare conviene migrare una scheda che conosci già. La procedura si fa due volte:

- la prima in una repo di prova, `sandbox_<tuonome>_pcb`, dove puoi sbagliare quanto vuoi;
- la seconda, identica, sulla repo vera della scheda.

Come esempio di scheda già migrata guarda `nereo_FC_pcb`.

### C0. Prima di iniziare

- Scegli una scheda che conosci bene, meglio se piccola.
- Dì a Davide Colabella come si chiama la tua sandbox, così dopo è facile archiviarla.

### C1. Trova l'ultima versione su Dropbox

1. Insieme a chi ha disegnato la scheda, trova la versione giusta: progetto, schematici, PCB, librerie, modelli 3D.
2. Se ci sono più cartelle tipo "finale", "v2_OK" o "(copy)", decidete adesso quale tenere, prima di copiare qualsiasi cosa.
3. Copia quella cartella in un posto temporaneo sul tuo PC, per esempio `Desktop/migrazione_<scheda>/`. Non lavorare dentro Dropbox.

### C2. Apri e salva con KiCad 10

1. Apri il `.kicad_pro` della copia con KiCad 10, apri schematico e PCB e salva.
2. Lancia ERC e DRC e segnati gli errori che ci sono già, così dopo sai quali non hai introdotto tu.

### C3. Crea la repo dal template

Ripeti i passi B1–B3, con il nome `sandbox_<tuonome>_pcb` la prima volta e con il nome definitivo la seconda.

### C4. Crea un branch per la migrazione

In GitHub Desktop: **Current Branch → New Branch**, nome `migrazione/import-dropbox`.

### C5. Copia solo i sorgenti dentro `hardware/`

Questi file vanno copiati direttamente in `hardware/`, non in una sottocartella:

| File | Note |
| --- | --- |
| `.kicad_pro` | il progetto, uno solo |
| `.kicad_sch` | tutti, compresi i sottofogli |
| `.kicad_pcb` | il PCB, con lo stesso nome del `.kicad_pro` |
| `sym-lib-table`, `fp-lib-table` | le tabelle delle librerie di progetto |
| simboli, footprint e modelli 3D usati solo da questa scheda | in `hardware/lib/local/` |

Questi invece non vanno copiati. Se finiscono nella PR, il bot la blocca e ti dice quale file togliere.

| File | Perché |
| --- | --- |
| `*-backups/`, `*.lck`, `fp-info-cache`, `_autosave-*` | file temporanei di KiCad |
| `.kicad_prl` | impostazioni personali dell'editor |
| gerber, forature, zip, render, PDF vecchi | li rigenera il bot |
| copie tipo `(copy)`, `_old`, `_v2_OK` | creano solo confusione |

> Quasi tutti questi file GitHub Desktop non li mostra nemmeno, perché sono in `.gitignore`. Se ne vedi qualcuno, togli la spunta prima del commit e cancellalo dalla cartella.

### C6. Sistema le librerie

Qui si sbaglia più spesso, quindi vai con calma.

1. Usa i simboli e i footprint delle librerie standard di KiCad quando ci sono.
2. Tutto il resto (simboli, footprint e modelli 3D fatti a mano o scaricati) va in `hardware/lib/local/`. Simboli copiati da librerie installate sul tuo PC, come `PoliTOcean`, vanno copiati anche loro lì: sul PC di un altro quella libreria non c'è.
3. In KiCad apri **Preferences → Manage Symbol Libraries** e **Preferences → Manage Footprint Libraries**, scheda **Project Specific Libraries**. Ogni percorso deve iniziare con `${KIPRJMOD}`, per esempio `${KIPRJMOD}/lib/local/scheda.kicad_sym`. Percorsi come `C:\Users\…` o cartelle Dropbox esistono solo sul tuo PC: il bot li riconosce e blocca la PR.
4. Controlla i modelli 3D: nel PCB apri le proprietà di un footprint, scheda **3D Models**. Vanno bene solo percorsi `${KIPRJMOD}/…` o quelli delle librerie di KiCad (`${KICAD10_3DMODEL_DIR}/…`). Per ogni modello che non trova, il bot ti avvisa.
5. Se hai cambiato librerie, aggiorna i componenti con **Tools → Update Symbols from Library** nello schematico e **Tools → Update Footprints from Library** nel PCB.
6. Rilancia ERC e DRC e confronta con gli errori che avevi segnato in C2.

### C7. Commit, push e pull request

1. Controlla l'elenco dei file a sinistra in GitHub Desktop: devono esserci solo sorgenti.
2. Nel campo **Summary** scrivi *Migrazione da Dropbox della scheda <nome>* e fai **Commit**. Poi **Publish branch**, **Create Pull Request**, compila la traccia nel browser e clicca **Create pull request**.

### C8. Controlla il risultato dell'Action

1. In fondo alla PR aspetta che il controllo finisca.
2. Se è rosso, clicca **Details**. In cima c'è il riepilogo *Controlli della scheda*, con l'elenco di cosa sistemare file per file. Se il riepilogo non elenca niente, l'errore è nella generazione dei file: clicca lo step rosso e leggi le ultime righe del log.
3. Se è verde, anche con qualche avviso ⚠️, apri **Details → Summary** e in fondo alla pagina scarica `pcb-outputs` dalla sezione **Artifacts**. Scompattalo e controlla:
   - in `docs/img/3d.png` che ci siano tutti i modelli 3D;
   - in `outputs/bom/<progetto>-ibom.html`, che si apre nel browser, che valori e quantità siano giusti. Se quel file manca (su alcune schede iBoM non riesce a generarlo, e la run lo segnala con un avviso), usa `outputs/bom/<progetto>-bom.html`.
4. Se devi correggere qualcosa, fai un nuovo commit sullo stesso branch e **Push origin**: l'Action riparte da sola.
5. Quando è tutto verde e corretto, clicca **Merge pull request**.

### C9. Esercitati su quello che faranno i membri (solo sandbox)

- [ ] Fai una modifica piccola (per esempio sposta un componente) con branch, commit, PR e merge.
- [ ] Prova il push rifiutato. Dopo un merge il bot fa un commit su `main`: se modifichi qualcosa su `main` senza fare pull e provi a fare push, GitHub Desktop ti chiede prima **Pull origin**.
- [ ] Aggiungi apposta un file `.zip` a una PR e guarda come lo segnala il bot.
- [ ] Rivedi una PR, anche tua, come descritto in D2.

### C10. Chiudi Dropbox (solo repo vera)

1. Quando la repo vera ha l'Action verde, il render completo e la BOM corretta, archivia la cartella Dropbox, per esempio rinominandola `ARCHIVIO_non_usare_<scheda>`.
2. Avvisa il team che da ora la scheda vive solo su GitHub.
3. Chiedi a Davide Colabella di archiviare la sandbox.

---

## Parte D. Il giro di una modifica e la revisione delle PR

### D1. Il giro di una modifica

| # | Passo | In GitHub Desktop |
| --- | --- | --- |
| 1 | Pull | Su `main` clicca **Fetch origin**, poi **Pull origin** se compare |
| 2 | Branch | **Current Branch → New Branch**, con un nome tipo `fix/…` o `feature/…` |
| 3 | Modifica in KiCad | Schematico e PCB come sempre |
| 4 | Commit e push | Spunta i file, scrivi il *Summary*, **Commit to …**, poi **Push origin** o **Publish branch** |
| 5 | Pull request | **Create Pull Request**, scrivendo cosa hai cambiato e perché. Il bot controlla da solo |
| 6 | Revisione e merge | La fa il responsabile della scheda |

Due regole valgono sempre. Fai pull prima di cominciare, perché dopo ogni merge il bot fa un commit con i render. E non fare push direttamente su `main`: ogni modifica passa da una pull request.

Lavorate uno alla volta sullo stesso `.kicad_pcb`. Git non sa unire due versioni di un file KiCad modificate in parallelo.

### D2. Come rivedere una pull request

1. Apri la PR dalla notifica o dalla tab **Pull requests**.
2. Leggi la descrizione: deve dire cosa è cambiato e perché.
3. Guarda i controlli in fondo. Se l'Action è rossa non si fa merge. Leggi anche gli eventuali avvisi ⚠️ nel riepilogo.
4. Da **Details → Summary → Artifacts** scarica `pcb-outputs` e guarda render e BOM. Il diff dei file KiCad è quasi illeggibile, quindi così fai prima a capire la modifica.
5. In **Files changed** controlla che i file cambiati abbiano senso. Backup, gerber e modifiche a mano in `docs/` li blocca già il bot.
6. Poi scegli **Review changes → Approve** e **Merge pull request**, oppure **Review changes → Request changes** con un commento su cosa sistemare.
7. Dopo il merge puoi cancellare il branch con **Delete branch**.

---

## Parte E. Dove trovare i risultati

| Cosa | Dove | Note |
| --- | --- | --- |
| Stato del lavoro | Tab **Actions** | Una riga per run. Se è rossa, apri il riepilogo |
| Render | Pagina principale della repo (README) | Il bot li aggiorna dopo ogni merge |
| BOM interattiva | Run dell'Action → **Artifacts** → `pcb-outputs` → `outputs/bom/*-ibom.html` | È un file HTML: si apre nel browser, anche offline. Accanto c'è anche `*-bom.html`, una tabella semplice |
| Varianti | Artifact `pcb-outputs-<variante>`, render in `docs/img/<variante>/` | Solo per le repo con più varianti della stessa scheda |
| Gerber, forature, PDF dello schema | Run dell'Action → **Artifacts** → `pcb-outputs` | I gerber sono in `outputs/gerbers`, pronti per il produttore |
| Modello 3D STEP | Run dell'Action → **Artifacts** → `pcb-outputs` → `outputs/3d/` | Per la meccanica: si importa in SolidWorks, Fusion, FreeCAD… |
| Versione da ordinare | **Releases → Draft a new release** | Crea un tag (per esempio `v1.0`) e aggiungi una riga alla tabella *Revisioni* del README |

Per vedere tutte le schede del team cerca su GitHub `org:PoliTOcean topic:electronics`.

---

## Parte F. Problemi frequenti

Di solito il riepilogo della run (**Actions**, apri la run, **Summary**) dice già cosa fare. Questi sono i casi più comuni.

| Messaggio del bot o sintomo | Cosa fare |
| --- | --- |
| *Questo file non va caricato (…)* | Cancella il file dalla cartella, fai un nuovo commit e **Push origin** |
| *Progetto KiCad fuori posto* o *più progetti KiCad* | Tieni un solo `.kicad_pro`, direttamente in `hardware/`. Se sono varianti della stessa scheda, una per cartella in `hardware/<variante>/` |
| *La libreria '…' usa il percorso 'C:\…'* | Correggi la tabella delle librerie con `${KIPRJMOD}/lib/local/…` (C6) |
| *La libreria punta a '…', ma il file non è nella repo* | Copia il file della libreria in `hardware/lib/local/` |
| *Modello 3D non trovato*, o render senza 3D | Metti il modello in `hardware/lib/local/` e usa un percorso con `${KIPRJMOD}` |
| *Il PCB non è stato salvato con KiCad 10* | Apri il progetto con KiCad 10, salva schematico e PCB, fai commit |
| *Questa PR modifica file in docs/* | `docs/` la aggiorna il bot. In GitHub Desktop fai tasto destro sul file → **Discard changes**, poi **Pull origin** |
| *Il nome … non segue il formato* | Rinomina la repo da **Settings → General → Repository name** |
| Il topic `electronics` non compare dopo mezz'ora | Avvisa Davide Colabella |
| Push rifiutato | Il bot ha fatto un commit prima di te: **Pull origin**, poi di nuovo **Push origin** |
| File che non si aprono | Qualcuno non usa KiCad 10 |
| PoliTOcean non compare come *Owner* | Ti manca il permesso di creare repo: chiedi a Davide Colabella |
| I membri non riescono a fare push | Non hanno accettato l'invito (A3) |
| Action rossa senza messaggi nel riepilogo | Clicca lo step rosso e leggi le ultime righe del log |

Se non riesci a risolvere, manda a Davide Colabella il link alla run e uno screenshot dell'errore.

---

## Appendice. Checklist da stampare

### Nuova repo (scheda nuova o migrata)

- [ ] Creata con *Use this template* da `template_electronics`, owner PoliTOcean, privata
- [ ] Nome `<rov>_<componente>_pcb`
- [ ] Topic `electronics` presente
- [ ] Clonata con GitHub Desktop, fuori da Dropbox
- [ ] Un solo progetto, direttamente in `hardware/`, percorsi con `${KIPRJMOD}`
- [ ] Prima PR con Action verde, render completo e BOM corretta
- [ ] README compilato (parti tra `<…>`) e riquadro iniziale cancellato
- [ ] Solo per le migrazioni: cartella Dropbox archiviata e team avvisato

### Le regole da ricordare

1. Fai pull prima di aprire KiCad.
2. Ogni modifica ha il suo branch.
3. Mai push diretti su `main`.
4. Merge solo con l'Action verde.
5. Tutti su KiCad 10.
6. Modelli 3D e librerie stanno nella repo, in `hardware/lib/local/`, sempre con `${KIPRJMOD}`.
7. Se l'Action è rossa, leggi il riepilogo: c'è scritto cosa fare.
