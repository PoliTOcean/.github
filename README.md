# PoliTOcean/.github

Profilo dell'organizzazione (`profile/`) e strumenti condivisi dalle repo PCB.

| Percorso | Cosa |
|---|---|
| `.github/workflows/kibot-pcb.yml` | Workflow condiviso: controlli della scheda, KiBot, render e BOM |
| `.github/workflows/pcb-setup.yml` | Ogni 15 minuti aggiunge il topic `electronics` alle repo `*_pcb` che non ce l'hanno |
| `kibot/pcb.kibot.yaml` | Config KiBot usata dalle repo senza `hardware/config.kibot.yaml` |
| `scripts/check_pcb.py` | Controlli (file da non caricare, percorsi assoluti, KiCad 10, …) |
| `scripts/status-pcb-repos.sh` | Stato di tutte le schede: versione workflow, PR di port, ultima run |
| `scripts/port-pcb-repos.sh` | Apre una PR di aggiornamento in ogni repo `*_pcb` con topic `electronics` |
| `guide/github-per-elettronica.md` | Tutorial per la sezione elettronica |

Il workflow ha tre job:

1. `prepare`: controlli e ricerca dei progetti;
2. `kibot`: uno per progetto;
3. `publish`: salva i render su main.

Una repo può avere un progetto in `hardware/`, oppure più varianti della stessa scheda, una per cartella `hardware/<variante>/`, come in `nereo_hub_pcb`. Per ogni variante il workflow genera i render in `docs/img/<variante>/`, i file di produzione in `outputs/<variante>/` e l'artifact `pcb-outputs-<variante>`. La BOM interattiva (iBoM) gira in un passaggio a parte: se fallisce, la run mostra un avviso e resta comunque la BOM HTML semplice.

## Per l'admin

### Una volta sola

Il setup delle schede (topic `electronics`) gira qui, in `.github/workflows/pcb-setup.yml`, ogni 15 minuti
e su richiesta da *Actions → Setup repo PCB → Run workflow*. Non gira nelle schede perché con il piano Free
i secret di organizzazione non si possono usare nelle repo private.

1. Fine-grained token dal tuo account: resource owner **PoliTOcean**, **All repositories**,
   *Repository → Administration: Read and write*. Scadenza: segnatela.
2. Secret di organizzazione **`PCB_SETUP_TOKEN`** con *Repository access → Selected repositories → solo `.github`*:
   così il token non è leggibile dalle altre repo pubbliche.
3. Alla scadenza: nuovo token e *Update secret*. Se il setup fallisce, la run in Actions è rossa e GitHub ti manda una email.

### Come si propaga una modifica

Le schede richiamano i workflow di questa repo con `@main`: **ogni merge qui vale subito per tutte**.
Cambiano invece solo con una PR in ogni repo i file che stanno nelle schede (`pcb.yml`, `config.kibot.yaml`, README).

1. **Prova su una sandbox prima del merge.** In una repo `sandbox_*_pcb` con un progetto vero, nel suo `pcb.yml`:
   ```yaml
   pcb:
     uses: PoliTOcean/.github/.github/workflows/kibot-pcb.yml@<branch>
     with:
       tools_ref: <branch>
   ```
   Apri una PR nella sandbox (deve essere verde, con render, STEP e BOM negli artifact), poi fai merge su main della sandbox
   (il bot deve salvare i render). Prova anche una PR con un errore voluto (es. un `.zip`).
2. **Merge su `main` di questa repo.**
3. **Controllo:** `scripts/status-pcb-repos.sh --run` rilancia il workflow su tutte le schede; dopo qualche minuto
   `scripts/status-pcb-repos.sh` mostra la tabella. Apri i link delle run non `success`: il riepilogo dice cosa non va.
4. **Se si è rotto qualcosa per tutti:** revert del merge qui → tutte le schede tornano alla versione prima.
5. **Port dei file nelle schede** (solo se cambiano `pcb.yml` o la config di serie):
   `scripts/port-pcb-repos.sh` (prova a vuoto), poi `--apply` apre una PR per repo. Ogni PR fa girare i controlli nuovi:
   merge di quelle verdi, le rosse si sistemano col responsabile della scheda. `status-pcb-repos.sh` mostra chi manca.
