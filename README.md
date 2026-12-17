# PoliTOcean/.github

Profilo dell'organizzazione (`profile/`) e strumenti condivisi dalle repo PCB.

| Percorso | Cosa |
|---|---|
| `.github/workflows/kibot-pcb.yml` | Workflow condiviso: controlli della scheda, KiBot, render e BOM |
| `.github/workflows/repo-setup.yml` | Setup automatico: topic `electronics`, GitHub Pages, controllo nome |
| `kibot/pcb.kibot.yaml` | Config KiBot usata dalle repo senza `hardware/config.kibot.yaml` |
| `scripts/check_pcb.py` | Controlli (file da non caricare, percorsi assoluti, KiCad 10, …) |
| `scripts/port-pcb-repos.sh` | Apre una PR di aggiornamento in ogni repo `*_pcb` con topic `electronics` |
| `guide/github-per-elettronica.md` | Tutorial per la sezione elettronica |

## Per l'admin

1. Crea il secret di organizzazione **`PCB_SETUP_TOKEN`** (fine-grained token o GitHub App sull'org, permessi
   *Administration: RW*, *Pages: RW*, *Metadata: R*), visibile alle repo pubbliche. Senza, il setup si limita a dire cosa fare a mano.
2. Merge di questo repo su `main`: da quel momento tutte le schede usano i controlli nuovi (anche senza port).
3. `scripts/port-pcb-repos.sh` (prova a vuoto), poi `--apply` per aprire le PR nelle repo esistenti.
