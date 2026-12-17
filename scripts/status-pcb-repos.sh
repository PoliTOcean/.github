#!/usr/bin/env bash
# Stato di tutte le repo PCB (nome *_pcb e topic electronics): versione del workflow, PR di port, ultima run.
# Da lanciare sul PC di un admin, con `gh` autenticato.
#
#   scripts/status-pcb-repos.sh          # tabella di stato
#   scripts/status-pcb-repos.sh --run    # rilancia il workflow su main in tutte le repo (dopo un aggiornamento),
#                                        # poi rilancia senza --run dopo qualche minuto per vedere i risultati
set -euo pipefail

ORG=PoliTOcean
BRANCH=chore/template-v2
RUN=false; [ "${1:-}" = "--run" ] && RUN=true

REPOS=$(gh search repos --owner "$ORG" --topic electronics --limit 200 --json name --jq '.[].name' | grep -E '_pcb$' || true)

printf '%-32s %-9s %-10s %-12s %s\n' REPO WORKFLOW "PR PORT" "ULTIMA RUN" LINK
for R in $REPOS; do
  # Versione del workflow su main: v2 = ha il commento 'Non modificare questo file'
  WF=$(gh api "repos/$ORG/$R/contents/.github/workflows/pcb.yml" -H 'Accept: application/vnd.github.raw' 2>/dev/null || true)
  if [ -z "$WF" ]; then VER="MANCA"
  elif echo "$WF" | grep -q 'Non modificare questo file'; then VER="v2"
  else VER="v1"; fi

  PR=$(gh pr list --repo "$ORG/$R" --head "$BRANCH" --state all --json state --jq '.[0].state // "-"' 2>/dev/null || echo "?")

  if $RUN && [ "$VER" != "MANCA" ]; then
    gh workflow run pcb.yml --repo "$ORG/$R" --ref main >/dev/null 2>&1 && STATE="lanciata" || STATE="ERRORE"
    LINK=""
  else
    LAST=$(gh run list --repo "$ORG/$R" --workflow pcb.yml --branch main --limit 1 \
             --json status,conclusion,url --jq '.[0] | "\(.conclusion // .status) \(.url)"' 2>/dev/null || true)
    STATE="${LAST%% *}"; LINK="${LAST#* }"
    [ -z "$LAST" ] && { STATE="nessuna"; LINK=""; }
  fi
  printf '%-32s %-9s %-10s %-12s %s\n' "$R" "$VER" "$PR" "$STATE" "$LINK"
done

$RUN && echo $'\nRun lanciate. Tra qualche minuto rilancia senza --run e apri i link delle run non "success".'
echo $'\nLegenda: WORKFLOW v2 = aggiornata · PR PORT OPEN = da rivedere e fare merge · ULTIMA RUN failure = apri il link, il riepilogo dice cosa sistemare.'
