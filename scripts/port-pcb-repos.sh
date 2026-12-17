#!/usr/bin/env bash
# Porta le repo PCB esistenti (nome *_pcb e topic electronics) alla nuova versione del template, aprendo una PR per ognuna.
# Da lanciare sul PC di un admin dell'org, con `gh` autenticato (gh auth login).
#
#   scripts/port-pcb-repos.sh            # prova a vuoto: mostra cosa farebbe
#   scripts/port-pcb-repos.sh --apply    # apre davvero le PR
#
# Cosa cambia in ogni repo:
#   - .github/workflows/pcb.yml  → versione nuova (controlli + config condivisa), toglie job vecchi (es. Cloudflare)
#   - hardware/config.kibot.yaml → cancellato se e' una copia non modificata di quello del template
#     (cosi' la repo usa la config condivisa e riceve gli aggiornamenti); se e' personalizzato resta.
set -euo pipefail

ORG=PoliTOcean
BRANCH=chore/template-v2
HERE="$(cd "$(dirname "$0")" && pwd)"
APPLY=false; [ "${1:-}" = "--apply" ] && APPLY=true
WORK="$(mktemp -d)"

# Le config "di serie" (attuale e versioni vecchie in kibot/legacy/): se coincidono, si possono togliere
normalize() { grep -v '^\s*#' "$1" | sed 's/[[:space:]]*#.*$//; s/[[:space:]]*$//' | grep -v '^$'; }
is_stock_config() {
  local f="$1" g
  for g in "$HERE"/../kibot/pcb.kibot.yaml "$HERE"/../kibot/legacy/*.yaml; do
    [ "$(normalize "$f")" = "$(normalize "$g")" ] && return 0
  done
  return 1
}

REPOS=$(gh search repos --owner "$ORG" --topic electronics --limit 200 --json name --jq '.[].name' | grep -E '_pcb$' || true)
[ -z "$REPOS" ] && { echo "Nessuna repo con topic electronics trovata."; exit 0; }

for R in $REPOS; do
  echo "=== $R"
  D="$WORK/$R"
  gh repo clone "$ORG/$R" "$D" -- --depth 1 -q
  cd "$D"
  git checkout -q -b "$BRANCH"
  mkdir -p .github/workflows
  cp "$HERE/pcb.yml.template" .github/workflows/pcb.yml
  NOTES="- Workflow aggiornato alla versione condivisa nuova (controlli con messaggi chiari, config KiBot condivisa)."
  if [ -f hardware/config.kibot.yaml ]; then
    if is_stock_config hardware/config.kibot.yaml; then
      git rm -q hardware/config.kibot.yaml
      NOTES="$NOTES"$'\n'"- Tolto \`hardware/config.kibot.yaml\`: era identico a quello del template, ora si usa la config condivisa."
    else
      NOTES="$NOTES"$'\n'"- \`hardware/config.kibot.yaml\` e' personalizzato: resta com'e'."
    fi
  fi
  if [ -f docs/index.html ]; then
    git rm -q docs/index.html
    NOTES="$NOTES"$'\n'"- Tolto \`docs/index.html\` (vecchia BOM per Pages): ora la BOM interattiva e' negli artifact."
  fi
  [ -f hardware/lib/local/.gitkeep ] || { mkdir -p hardware/lib/local; touch hardware/lib/local/.gitkeep; }
  git add -A
  if git diff --cached --quiet; then echo "  gia' aggiornata"; cd - >/dev/null; continue; fi
  git diff --cached --stat
  if $APPLY; then
    git commit -q -m "Aggiorna alla versione 2 del template PCB"
    git push -q -u origin "$BRANCH"
    gh pr create --repo "$ORG/$R" --head "$BRANCH" --title "Aggiorna alla versione 2 del template PCB" \
      --body "$NOTES"$'\n\n'"Controlla che l'Action sia verde (eventuali avvisi gialli sono da sistemare con calma), poi fai merge."
  fi
  cd - >/dev/null
done
$APPLY || echo $'\nProva a vuoto: rilancia con --apply per aprire le PR.'
