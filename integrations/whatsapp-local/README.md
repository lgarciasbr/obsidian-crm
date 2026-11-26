# Optional WhatsApp Local integration

This desktop-only Python integration lives in the CRM project, outside the Obsidian plugin bundle. It reads CRM people and group selections and calls the public `wa` CLI. The plugin itself still makes no network requests and does not require Python or WhatsApp Local.

## Responsibilities

- **CRM integration:** reads `crmRoot`, `crm/person` notes and phone fields; selects people/groups/accounts, decides vault paths, writes a scoped sync status.
- **WhatsApp Local:** owns account credentials, sources (Desktop/WAHA/wacli), collection, identity lookup, media, local transcription, export and history preservation.
- **Boundary:** JSON v1 over subprocess arguments/stdin/stdout. No imports of `whatsapp_local` internals. Note contents and phone numbers never become shell commands.

## Fresh installation

1. Install and configure the [WhatsApp Local motor](https://github.com/lgarciasbr/whatsapp-local) with its installer. Confirm accounts using `wa contas --testar`. This integration requires a version exposing `wa catalogo` and `wa lote`; older releases do not work. Python 3.9+, ffmpeg, whisper.cpp and a local transcription model are required by the motor.
2. Install/configure the CRM plugin. Set **Root folder** and create the `People/` folder. Put phone numbers in the people's notes.
3. Clone this CRM repository (BRAT's plugin download does not include these Python files). From its root:

```bash
python3 integrations/whatsapp-local/crm_whatsapp.py configurar \
  --vault ~/Obsidian/MyVault --contas work personal --confirmado
```

4. Optionally install the agent skill. Pi example:

```bash
python3 integrations/whatsapp-local/crm_whatsapp.py instalar-skill \
  --diretorio ~/.pi/agent/skills
```

Use `~/.claude/skills` or `~/.codex/skills` for the corresponding agent. This creates a directory symlink to the clone; keep the clone in place and reload agent resources. Windows symlinks may need Developer Mode; manual skill installation is also possible. Windows remains untested.

5. Preview selection, then sync:

```bash
python3 integrations/whatsapp-local/crm_whatsapp.py sync --previa
python3 integrations/whatsapp-local/crm_whatsapp.py sync
python3 integrations/whatsapp-local/crm_whatsapp.py sync --pessoa "Jane Doe"
```

`--resumo` prints only state counts, without contact names or output paths, for scheduler/agent logs. `--previa` updates the account catalog but writes no transcript or status. `--pessoa` uses an exact note basename and excludes groups and other people. `--forcar` rereads messages even if the last-message hint has not changed. `--wa /absolute/path/to/wa` selects the executable; use global options **before** the subcommand. No shell command strings are accepted.

## Private configuration

Default: `~/.config/obsidian-crm/whatsapp-local.json` (XDG_CONFIG_HOME respected, APPDATA on Windows). Override with global `--config <path>`.

```json
{
  "versao": 1,
  "vault": "~/Obsidian/MyVault",
  "contas": ["work", "personal"],
  "dias": 30,
  "pessoas": {"Jane Doe": "5511999999999@c.us"},
  "grupos": [{"conversa": "120363000000000001@g.us", "nome": "Client Project", "conta": "work"}]
}
```

`wa_config` can point to a non-default motor config; credentials remain in that motor's own files. `pasta_crm` is optional; otherwise read from the plugin's `crmRoot`. `ddi_padrao` defaults to 55. Groups are opt-in by stable id, never all joined groups. `pessoas` holds explicitly confirmed associations, useful for old numbers; ordinary people are found by `phone`. Never populate these links by name matching alone.

One folder per conversation: principal account uses the person's note basename; other accounts append the account name. Additional confirmed/phone conversations in the same account append the phone. These conventions preserve existing folders from the previous integration. Title falls back to the CRM name for unsaved contacts.

Outputs: `<crmRoot>/WhatsApp/People/<person>/`, `Group/<group>/` and `Status da sincronização.md`, including the actual scope. Original notes, `phone`, `crm_id` and agent guides are read-only. A partial media/transcription result is explicitly marked partial; exit code 1 means error or partial result. A pending person without a phone does not pretend to have an export.

## Migrate the old integration

Back up your vault first. Preview, then apply:

```bash
python3 integrations/whatsapp-local/crm_whatsapp.py migrar \
  --wa-config ~/.config/whatsapp-local/config.json
python3 integrations/whatsapp-local/crm_whatsapp.py migrar \
  --wa-config ~/.config/whatsapp-local/config.json --confirmado
```

Migration copies only the CRM options (vault, accounts selected by name, confirmed identities, groups and period). It never copies credentials or motor account definitions. A private timestamped backup of the old config is created. Only after saving the new integration config successfully is `sync.obsidian_crm` removed from the motor config. Other motor settings, account caches, existing exports and generic sync lists remain untouched. A different destination config is refused, and rerunning the completed migration is a no-op.

After migration, CRM requests must use this script/skill, not `wa sync`. If you previously scheduled `wa sync` exclusively for CRM exports, replace that scheduler's command with this script's `sync`; it no longer selects CRM notes. `wa coletar` schedules do not change. This operation does not edit schedules automatically.

## Operation and safety

- The integration calls `wa catalogo`, builds a list and calls `wa lote`. Each call refreshes each selected wacli account once; there are two refresh phases, not one refresh per contact. A failed refresh prevents exporting that account's old mirror as current.
- The motor holds its shared collection/sync lock. If busy, report the error, never kill or restart the other process.
- Paths resolve inside the chosen vault/CRM `WhatsApp/` subtree. Escaping symlinks, conflicting output folders and ambiguous identities are refused before export.
- Local config/backups have mode 600 on POSIX. Exports, transcripts, config, media, session databases and real contacts must never enter Git. Protect vault backups too.
- WhatsApp Local is read-only toward conversations: no sending or marking read. History availability still depends on the linked device and media availability.
- No plugin release, UI change or automatic WhatsApp pairing is involved.

## Local Orca schedule

The local automation **Transcripts WhatsApp do CRM**, ID `7084eb90-a7ae-4ae4-84f4-9b198777bae4`, belongs to this CRM project's existing checkout and runs every 30 minutes (`15,45 * * * *`, America/Sao_Paulo), offset from collection at minutes 0/30. The precheck runs `/bin/sh integrations/whatsapp-local/sync-agendado.sh` (inverted exit status), which calls `crm_whatsapp.py sync --resumo` and records state counts in a private log at `${XDG_STATE_HOME:-~/.local/state}/obsidian-crm/whatsapp-sync.log`. Success is `skipped_precheck`, without starting any LLM. On failure, a Pi agent can report the log without retrying, changing configuration, pairing or sending messages; this report depends on provider availability, but a successful sync does not. The precheck limit is 600 seconds: unusually long runs may time out and must not be reported as success. “Run now” bypasses the precheck and only reports the log; use `/bin/sh integrations/whatsapp-local/sync-agendado.sh` to test the actual sync. It requires Orca open and the computer awake.

The old `io.github.whatsapp-local.sync` LaunchAgent was disabled locally during migration; its plist/app and a private backup were preserved for rollback. Its old `wa sync` command no longer selects CRM notes. The independent `wa coletar` automation was not changed. These local schedules are not installed or enabled for a person cloning the repository; choose your own scheduler if desired. To restore the previous operation, restore the paired motor version/config and re-enable its LaunchAgent, rather than running both exports at once.

## Tests

```bash
python3 -m unittest discover -s integrations/whatsapp-local/tests -q
# Full subprocess boundary test with a sibling motor checkout, synthetic data only:
WHATSAPP_LOCAL_CLI=/path/to/whatsapp-local/wa \
  python3 -m unittest discover -s integrations/whatsapp-local/tests -q
```

The tests cover private/idempotent migration, multiple accounts, Brazilian/international phone resolution, explicit old numbers, ambiguity, missing accounts, output collisions, symlink traversal, scoped sync and preservation. The optional subprocess test creates a fake wacli mirror and exercises the real public CLI without network or user contacts. No production vault is required.
