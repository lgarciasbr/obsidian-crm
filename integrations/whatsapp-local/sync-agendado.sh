#!/bin/sh
# SPDX-FileCopyrightText: 2026 Leandro Garcia
# SPDX-License-Identifier: MIT
# Entrada opcional para o agendador; usa só a configuração privada do usuário.
set -u
cd "$(dirname "$0")" || exit 1
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:$PATH"
umask 077
pasta="${XDG_STATE_HOME:-$HOME/.local/state}/obsidian-crm"
mkdir -p "$pasta" || exit 1
log="$pasta/whatsapp-sync.log"
printf '\n== %s transcripts CRM\n' "$(date '+%F %T')" >> "$log"
python3 -u crm_whatsapp.py sync --resumo >> "$log" 2>&1
codigo=$?
printf 'codigo=%s\n' "$codigo" >> "$log"
exit "$codigo"
