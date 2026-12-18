#!/usr/bin/env python3
"""Controlli sulle repo PCB di PoliTOcean, con messaggi pensati per chi non usa git tutti i giorni.

Uso: check_pcb.py [--base <sha>]   (da lanciare nella radice della repo)
Scrive annotazioni GitHub (::error / ::warning) e un riepilogo in $GITHUB_STEP_SUMMARY.
Esce con codice 1 se c'e' almeno un errore.
"""
import os
import re
import subprocess
import sys
from pathlib import Path

errors, warnings = [], []


def err(msg, file=None):
    errors.append((file, msg))


def warn(msg, file=None):
    warnings.append((file, msg))


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True).stdout


tracked = [l for l in git("ls-files").splitlines() if l]

# 1. Progetti KiCad. Due layout ammessi:
#    - un progetto solo, direttamente in hardware/
#    - varianti della stessa scheda: un progetto per sottocartella, hardware/<variante>/
pros = [f for f in tracked if f.endswith(".kicad_pro")]
top = [f for f in pros if f.startswith("hardware/") and f.count("/") == 1]
sub = [f for f in pros if f.startswith("hardware/") and f.count("/") == 2 and not f.startswith("hardware/lib/")]
if top:
    projects = top
    misplaced = [f for f in pros if f not in top]
else:
    projects = sub
    misplaced = [f for f in pros if f not in sub]
for f in misplaced:
    err("Progetto KiCad fuori posto: va messo direttamente dentro hardware/ "
        "(oppure, per le varianti della stessa scheda, in hardware/<variante>/).", f)
if len(top) > 1:
    err("In hardware/ ci sono piu' progetti KiCad (" + ", ".join(top) +
        "). Ne serve uno solo: cancella le copie vecchie. Se sono varianti della stessa scheda, "
        "mettile ciascuna in una sottocartella hardware/<variante>/.")
by_dir = {}
for f in sub if not top else []:
    by_dir.setdefault(os.path.dirname(f), []).append(f)
for d, fs in by_dir.items():
    if len(fs) > 1:
        err(f"In {d}/ ci sono piu' progetti KiCad (" + ", ".join(fs) + "). Ne serve uno per cartella.")
proj_dirs = sorted({os.path.dirname(f) for f in projects})


def resolve(uri, prjdir):
    """Percorso nella repo di un URI con ${KIPRJMOD}, relativo alla cartella del progetto."""
    return Path(os.path.normpath(os.path.join(prjdir, uri.replace("${KIPRJMOD}", "", 1).lstrip("/"))))


# 2. File che non devono stare nella repo
FORBIDDEN = [
    (r"\.kicad_prl$", "impostazioni personali dell'editor"),
    (r"-backups/", "backup automatici di KiCad"),
    (r"(^|/)_restore_backup", "backup automatici di KiCad"),
    (r"\.bak$", "copia di backup di un file"),
    (r"(^|/)_autosave-", "salvataggio automatico di KiCad"),
    (r"\.lck$", "file di lock: KiCad era aperto"),
    (r"(^|/)fp-info-cache$", "cache di KiCad"),
    (r"\.(gbr|gtl|gbl|gto|gbo|gts|gbs|gko|drl|gbrjob)$", "gerber/forature: li genera il bot"),
    (r"\.(zip|rar|7z)$", "archivi: non servono, i file di produzione li genera il bot"),
    (r"\((copy|copia)\)|_old\.|_OK\.|[ _-]v\d+_?(finale|ok)", "copia di un file: tieni solo la versione buona"),
]
for f in tracked:
    for rx, why in FORBIDDEN:
        if re.search(rx, f, re.IGNORECASE):
            err(f"Questo file non va caricato ({why}). Cancellalo e fai un nuovo commit.", f)
            break

# 3. Percorsi delle librerie
ABS = re.compile(r'([A-Za-z]:[\\/]|^/|/Users/|/home/|Dropbox|OneDrive|Google Drive)')
OK_VAR = re.compile(r'^\$\{(KIPRJMOD|KICAD\d*_[A-Z0-9_]+)\}')
tables = [(d + "/" + t, d) for d in (proj_dirs or ["hardware"]) for t in ("sym-lib-table", "fp-lib-table")]
for table, prjdir in tables:
    if table not in tracked:
        continue
    for m in re.finditer(r'\(name "([^"]*)"\).*?\(uri "([^"]*)"\)', Path(table).read_text(errors="ignore")):
        name, uri = m.groups()
        if not OK_VAR.match(uri):
            err(f"La libreria '{name}' usa il percorso '{uri}', che esiste solo sul PC di chi l'ha aggiunta. "
                "Deve iniziare con ${KIPRJMOD}/ (es. ${KIPRJMOD}/lib/local/...).", table)
        elif uri.startswith("${KIPRJMOD}"):
            p = resolve(uri, prjdir)
            if not p.exists():
                err(f"La libreria '{name}' punta a '{uri}', ma il file non e' nella repo. "
                    "Copialo in hardware/lib/local/ (se e' la libreria condivisa: submodule non scaricato).", table)

# 4. Modelli 3D e versione KiCad nel PCB
for pro in projects:
    pcb = Path(pro[:-len(".kicad_pro")] + ".kicad_pcb")
    sch = Path(pro[:-len(".kicad_pro")] + ".kicad_sch")
    if not pcb.exists():
        err(f"Manca {pcb.name}: il PCB deve avere lo stesso nome del progetto.", pro)
        continue
    if not sch.exists():
        err(f"Manca {sch.name}: lo schematico principale deve avere lo stesso nome del progetto.", pro)
    text = pcb.read_text(errors="ignore")
    gv = re.search(r'\(generator_version "(\d+)', text)
    if not gv or int(gv.group(1)) < 10:
        warn("Il PCB non e' stato salvato con KiCad 10. Aprilo con KiCad 10, salva schematico e PCB, e fai un nuovo commit.",
            str(pcb))
    missing = set()
    for model in re.findall(r'\(model "([^"]+)"', text):
        if ABS.search(model) and not model.startswith("${"):
            err(f"Modello 3D con percorso assoluto: '{model}'. Spostalo in hardware/lib/local/ "
                "e usa ${KIPRJMOD}/lib/local/...; altrimenti manca nel render.", str(pcb))
        elif not model.startswith("${") and model not in missing:
            missing.add(model)
            warn(f"Modello 3D indicato solo col nome del file: '{model}'. Mettilo in hardware/lib/local/ "
                 "e usa ${KIPRJMOD}/lib/local/...; altrimenti manca nel render e nello STEP.", str(pcb))
        elif model.startswith("${KIPRJMOD}"):
            p = resolve(model, os.path.dirname(pro))
            if not p.exists() and model not in missing:
                missing.add(model)
                warn(f"Modello 3D non trovato nella repo: '{model}'. Il componente mancherà nel render 3D.", str(pcb))

# 5. Nelle PR nessuno deve toccare docs/ a mano (lo aggiorna il bot)
base = sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == "--base" else None
if base:
    changed = git("diff", "--name-only", "--diff-filter=AMR", f"{base}...HEAD").splitlines()
    touched = [f for f in changed if f.startswith("docs/")]
    if touched:
        err("Questa PR modifica file in docs/ (" + ", ".join(touched[:5]) + "). Quella cartella la aggiorna il bot: "
            "annulla queste modifiche (in GitHub Desktop: tasto destro sul file → Discard changes) e fai Pull origin.")

# Output
for kind, items in (("error", errors), ("warning", warnings)):
    for f, msg in items:
        print(f"::{kind}{' file=' + f if f else ''}::{msg}")

summary = os.environ.get("GITHUB_STEP_SUMMARY")
if summary:
    with open(summary, "a") as s:
        if not errors and not warnings:
            s.write("### ✅ Controlli della scheda superati\n\n")
        else:
            s.write(f"### {'❌' if errors else '⚠️'} Controlli della scheda: {len(errors)} errori, {len(warnings)} avvisi\n\n")
            for icon, items in (("❌", errors), ("⚠️", warnings)):
                for f, msg in items:
                    s.write(f"- {icon} {'`' + f + '`: ' if f else ''}{msg}\n")
            s.write("\nCorreggi sul tuo PC, fai un nuovo commit sullo stesso branch e **Push origin**: il controllo riparte da solo.\n\n")

sys.exit(1 if errors else 0)
