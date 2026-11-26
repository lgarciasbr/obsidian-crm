#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Leandro Garcia
# SPDX-License-Identifier: MIT
"""CLI opcional da integração CRM → WhatsApp Local. Não faz parte do plugin Obsidian."""
import argparse
import copy
import datetime
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile

from integracao import ErroIntegracao, Motor, pasta_crm, sincronizar


def config_padrao():
    base = os.environ.get("APPDATA") if sys.platform == "win32" else os.environ.get("XDG_CONFIG_HOME")
    return Path(base or Path.home() / ".config") / "obsidian-crm/whatsapp-local.json"


def ler(caminho):
    with Path(caminho).expanduser().open(encoding="utf-8") as f:
        return json.load(f)


def validar(conf):
    if not isinstance(conf, dict) or conf.get("versao") != 1:
        raise ErroIntegracao("Configuração deve ter versao: 1.")
    contas = conf.get("contas")
    if not isinstance(contas, list) or not contas or any(not isinstance(n, str) or not n for n in contas):
        raise ErroIntegracao("Selecione contas válidas do WhatsApp Local.")
    if type(conf.get("dias", 30)) is not int or conf.get("dias", 30) < 1:
        raise ErroIntegracao("dias deve ser um inteiro positivo.")
    pasta_crm(conf)
    return conf


def gravar(caminho, dados):
    """Salva atomicamente com backup privado. Não sobrescreve configuração diferente sem backup."""
    caminho = Path(caminho).expanduser()
    caminho.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    if caminho.exists():
        if ler(caminho) == dados:
            return None
        backup = caminho.with_name(caminho.name + "." + datetime.datetime.now().strftime("%Y%m%d-%H%M%S-%f") + ".bak")
        shutil.copy2(caminho, backup)
        backup.chmod(0o600)
    else:
        backup = None
    fd, tmp = tempfile.mkstemp(dir=caminho.parent, prefix=".config-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)
            f.write("\n")
        os.replace(tmp, caminho)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)
    return str(backup) if backup else None


def migrar(wa_config, destino, confirmado=False):
    original = ler(wa_config)
    antigo = original.get("sync", {}).get("obsidian_crm")
    if not antigo:
        if Path(destino).expanduser().exists():
            validar(ler(destino))
            return "Integração já migrada; nada alterado."
        raise ErroIntegracao("Não há sync.obsidian_crm para migrar.")
    nomes = antigo.get("contas") or [antigo.get("conta") or original.get("conta_padrao")]
    if any(n not in original.get("contas", {}) for n in nomes):
        raise ErroIntegracao("Uma conta selecionada não existe no WhatsApp Local.")
    conf = {"versao": 1, "vault": antigo["vault"], "contas": nomes,
            "dias": original.get("sync", {}).get("dias", 30)}
    # Allowlist: não levar contas, URL, API key, whisper ou pasta de cache para o CRM.
    for campo in ("pasta_crm", "ddi_padrao", "pessoas", "grupos"):
        if campo in antigo:
            conf[campo] = copy.deepcopy(antigo[campo])
    conf["wa_config"] = str(Path(wa_config).expanduser().resolve())
    validar(conf)
    if Path(destino).expanduser().resolve() == Path(wa_config).expanduser().resolve():
        raise ErroIntegracao("A configuração da integração precisa ser outro arquivo.")
    if Path(destino).expanduser().exists() and ler(destino) != conf:
        raise ErroIntegracao("O destino já tem outra integração; não será sobrescrita pela migração.")
    if not confirmado:
        return "Prévia: opções do CRM serão movidas, sem credenciais; nenhum arquivo alterado. Use --confirmado."
    # Salvar o destino primeiro; se houver falha, o caminho antigo continua intacto.
    gravar(destino, conf)
    if ler(wa_config) != original:
        raise ErroIntegracao("O config do WhatsApp mudou durante a migração; não foi removida a integração antiga.")
    novo = copy.deepcopy(original)
    novo["sync"].pop("obsidian_crm")
    backup = gravar(wa_config, novo)
    return f"Migrado. Configuração da integração: {destino}. Backup do config anterior: {backup}."


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--config", default=str(config_padrao()), help="JSON privado da integração")
    p.add_argument("--wa", default="wa", help="executável do WhatsApp Local (um caminho, sem argumentos de shell)")
    sub = p.add_subparsers(dest="comando", required=True)
    s = sub.add_parser("configurar", help="configura sem ler mensagens nem alterar notas")
    s.add_argument("--vault", required=True)
    s.add_argument("--contas", nargs="+", required=True)
    s.add_argument("--wa-config")
    s.add_argument("--confirmado", action="store_true")
    s = sub.add_parser("migrar", help="migra o sync.obsidian_crm antigo com backup")
    s.add_argument("--wa-config", required=True)
    s.add_argument("--confirmado", action="store_true")
    s = sub.add_parser("sync", help="atualiza os transcripts das pessoas e grupos selecionados")
    s.add_argument("--pessoa", help="nome exato da nota People/; sem grupos neste modo")
    s.add_argument("--previa", action="store_true", help="atualiza catálogo e mostra o plano, sem escrever transcripts/status")
    s.add_argument("--forcar", action="store_true", help="relê o histórico mesmo sem mudança na última mensagem")
    s.add_argument("--resumo", action="store_true", help="mostra apenas contagens, sem nomes ou caminhos de conversas")
    s = sub.add_parser("instalar-skill", help="instala a skill no diretório do agente escolhido")
    s.add_argument("--diretorio", required=True, help="ex.: ~/.pi/agent/skills")
    a = p.parse_args(argv)
    try:
        if a.comando == "migrar":
            print(migrar(a.wa_config, a.config, a.confirmado))
        elif a.comando == "configurar":
            novo = {"versao": 1, "vault": str(Path(a.vault).expanduser().resolve()),
                    "contas": list(dict.fromkeys(a.contas)), "dias": 30}
            if a.wa_config:
                novo["wa_config"] = str(Path(a.wa_config).expanduser().resolve())
            if Path(a.config).expanduser().exists():
                atual = ler(a.config)
                if atual.get("vault") != novo["vault"]:
                    raise ErroIntegracao("Já existe integração com outro cofre; use outro --config.")
                novo["dias"] = atual.get("dias", 30)
                atual.update(novo)
                novo = atual
            validar(novo)
            if a.confirmado:
                gravar(a.config, novo)
                print("Integração configurada. Notas do CRM não foram alteradas.")
            else:
                print("Configuração validada. Use --confirmado para salvar.")
        elif a.comando == "instalar-skill":
            destino = Path(a.diretorio).expanduser() / "crm-whatsapp-local"
            origem = Path(__file__).resolve().parent / "skill"
            if destino.is_symlink() and destino.resolve() == origem:
                print("Skill já instalada.")
            elif destino.exists() or destino.is_symlink():
                raise ErroIntegracao("Já existe uma skill nesse caminho; não sobrescrevi.")
            else:
                destino.parent.mkdir(parents=True, exist_ok=True)
                destino.symlink_to(origem, target_is_directory=True)
                print("Skill instalada. Recarregue os recursos do agente para descobri-la.")
        else:
            conf = validar(ler(a.config))
            r = sincronizar(conf, Motor(a.wa, conf.get("wa_config")), a.pessoa, a.previa, a.forcar)
            if a.resumo:
                from collections import Counter
                print(json.dumps({"previa": r["previa"], "contagens": dict(Counter(i["estado"] for i in r["resultados"]))}))
            else:
                print(json.dumps(r, ensure_ascii=False, indent=2))
            return int(any(i["estado"] in ("erro", "parcial") for i in r["resultados"]))
        return 0
    except (ErroIntegracao, OSError, ValueError, KeyError) as e:
        print("Erro: " + str(e), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
