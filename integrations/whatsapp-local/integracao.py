# SPDX-FileCopyrightText: 2026 Leandro Garcia
# SPDX-License-Identifier: MIT
"""Regras do CRM e cliente da CLI pública do WhatsApp Local. Somente biblioteca padrão."""
import datetime
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile


class ErroIntegracao(Exception):
    pass


def dentro(raiz, caminho):
    raiz, caminho = Path(raiz).resolve(), Path(caminho).resolve()
    try:
        caminho.relative_to(raiz)
    except ValueError:
        raise ErroIntegracao("O caminho de saída sai da pasta permitida do CRM.")
    return caminho


def pasta_crm(conf):
    vault = Path(conf["vault"]).expanduser().resolve()
    if not vault.is_dir():
        raise ErroIntegracao("Cofre do Obsidian não encontrado.")
    raiz = conf.get("pasta_crm")
    if not raiz:
        with (vault / ".obsidian/plugins/crm/data.json").open(encoding="utf-8") as f:
            raiz = json.load(f).get("crmRoot", "CRM")
    if not isinstance(raiz, str) or Path(raiz).is_absolute():
        raise ErroIntegracao("pasta_crm deve ser relativa ao cofre.")
    crm = dentro(vault, vault / raiz)
    if crm == vault or not (crm / "People").is_dir():
        raise ErroIntegracao("Pasta People/ do CRM não encontrada; configure o plugin primeiro.")
    return crm


def campo(texto, chave):
    partes = texto.split("---", 2)
    if len(partes) < 3 or partes[0].strip():
        return ""
    m = re.search(r"^" + re.escape(chave) + r":\s*(.*?)\s*$", partes[1], re.M)
    return m.group(1).strip().strip("\"'") if m else ""


def telefone(texto, ddi="55"):
    n = "".join(c for c in texto if c.isdigit())
    return ddi + n if n and not texto.strip().startswith("+") and len(n) in (10, 11) else n


def variantes(n):
    out = {n} if n else set()
    if n.startswith("55"):
        if len(n) == 13 and n[4] == "9":
            out.add(n[:4] + n[5:])
        elif len(n) == 12:
            out.add(n[:4] + "9" + n[4:])
    return out


def formatar(n):
    if len(n) in (12, 13) and n.startswith("55"):
        return f"+55 {n[2:4]} {n[4:-4]}-{n[-4:]}"
    return "+" + n if n else ""


def limpar(nome):
    # Mesma convenção de nomes de pasta já exportados, independente do código do motor.
    return re.sub(r'[\\/:*?"<>|#^\[\]]', "-", nome).strip()


class Motor:
    def __init__(self, executavel="wa", config=None):
        self.cmd = [str(executavel)] + (["--config", str(config)] if config else [])

    def chamar(self, args, pedido=None):
        try:
            r = subprocess.run(self.cmd + args, input=json.dumps(pedido, ensure_ascii=False) if pedido else None,
                               capture_output=True, text=True, timeout=3600)
        except (OSError, subprocess.TimeoutExpired) as e:
            raise ErroIntegracao(f"Não consegui executar o WhatsApp Local: {type(e).__name__}.")
        try:
            dados = json.loads(r.stdout)
        except ValueError:
            raise ErroIntegracao("WhatsApp Local não devolveu JSON v1. Confira a versão, configuração e execução do wa.")
        if not isinstance(dados, dict) or dados.get("versao") != 1:
            raise ErroIntegracao("Contrato JSON incompatível; esta integração exige versao 1.")
        if r.returncode not in (0, 1):
            raise ErroIntegracao("WhatsApp Local encerrou com código inesperado.")
        return dados

    def catalogo(self, contas):
        dados = self.chamar(["catalogo", "--contas"] + contas)
        if not isinstance(dados.get("contas"), list):
            raise ErroIntegracao("Catálogo do motor inválido.")
        return dados

    def executar(self, pedido):
        dados = self.chamar(["lote", "--lista", "-"], pedido)
        if not isinstance(dados.get("resultados"), list):
            raise ErroIntegracao("Resultado do motor inválido.")
        return dados


def pessoas(crm, ddi, somente=None):
    out = []
    for arquivo in sorted((crm / "People").glob("*.md")):
        dentro(crm, arquivo)
        texto = arquivo.read_text(encoding="utf-8")
        if campo(texto, "type") == "crm/person" and (somente is None or arquivo.stem == somente):
            out.append((arquivo.stem, telefone(campo(texto, "phone"), ddi)))
    if somente and not out:
        raise ErroIntegracao("Pessoa não encontrada de forma exata em People/.")
    return out


def planejar(conf, catalogo, somente=None):
    crm = pasta_crm(conf)
    destino = dentro(crm, crm / "WhatsApp")
    contas = conf["contas"]
    dados = {c["nome"]: c for c in catalogo["contas"]}
    tarefas, registros, usados, pastas = [], [], set(), set()

    def registrar(estado, rotulo, mensagem):
        registros.append({"estado": estado, "rotulo": rotulo, "mensagem": mensagem})

    def adicionar(conta, conv, tipo, pasta, nome):
        rotulo = tipo + "/" + pasta
        chave = (conta, conv["id"])
        if chave in usados:
            registrar("pendente", rotulo, "Conversa já associada a outra pessoa; conferir duplicidade.")
            return
        pai = dentro(destino, destino / tipo)
        caminho = dentro(destino, pai / limpar(pasta))
        if caminho in pastas:
            raise ErroIntegracao("Duas conversas apontam para a mesma pasta; confira as associações.")
        pastas.add(caminho)
        usados.add(chave)
        tarefas.append({"ref": str(len(tarefas)), "conta": conta, "conversa": conv["id"],
                        "destino": str(pai), "pasta": limpar(pasta), "nome": nome,
                        "dias": conf.get("dias", 30), "rotulo": rotulo})

    for nome, tel in pessoas(crm, conf.get("ddi_padrao", "55"), somente):
        achou = False
        confirmado = (conf.get("pessoas") or {}).get(nome)
        if isinstance(confirmado, dict):
            confirmado = confirmado.get("jid")
        avisos = []
        for conta in contas:
            c = dados.get(conta)
            if not c or c.get("erro"):
                registrar("erro", "People/" + nome + " (" + conta + ")", "Conta indisponível; nenhum transcript atualizado nela.")
                continue
            convs = c["conversas"]
            candidatos = [v for v in convs if not v["grupo"] and v["id"] == confirmado] if confirmado else []
            jids = set()
            for n in variantes(tel):
                jids.update(c.get("telefones", {}).get(n, []))
            por_tel = [v for v in convs if not v["grupo"] and
                       (v["id"] in jids or v["id"].split("@")[0] in variantes(tel))] if tel else []
            if len(por_tel) > 1:
                avisos.append("Mais de uma conversa para o telefone na conta " + conta)
            else:
                candidatos += [v for v in por_tel if v["id"] not in {x["id"] for x in candidatos}]
            for i, conv in enumerate(candidatos):
                achou = True
                n = conv["id"].split("@")[0] if conv["id"].endswith(("@c.us", "@s.whatsapp.net")) else tel
                partes = ([] if conta == contas[0] else [conta]) + ([] if i == 0 else [formatar(n)])
                pasta = nome + (" (" + ", ".join(partes) + ")" if partes else "")
                titulo = (conv.get("nome") or "").strip()
                if not titulo or titulo.lstrip("+").replace(" ", "").replace("-", "").isdigit():
                    titulo = nome
                adicionar(conta, conv, "People", pasta, titulo)
        for aviso in avisos:
            registrar("pendente", "People/" + nome, aviso + ". Nenhuma associação por nome foi feita.")
        if not achou and not avisos:
            registrar("pendente", "People/" + nome, "Telefone não preenchido ou sem conversa nas contas; nenhuma associação por nome.")

    for grupo in ([] if somente else conf.get("grupos", [])):
        conta = grupo.get("conta") or contas[0]
        alvo = grupo.get("conversa") or grupo.get("jid")
        nome = grupo.get("nome") or alvo
        c = dados.get(conta)
        if not c or c.get("erro"):
            registrar("erro", "Group/" + nome, "Conta indisponível.")
            continue
        candidatos = [v for v in c["conversas"] if v["grupo"] and v["id"] == alvo]
        if not candidatos and "@" not in alvo:
            candidatos = [v for v in c["conversas"] if v["grupo"] and (v.get("nome") or "").casefold() == alvo.casefold()]
        if len(candidatos) != 1:
            registrar("pendente", "Group/" + nome, "Grupo ausente ou ambíguo; selecione o id exato.")
            continue
        adicionar(conta, candidatos[0], "Group", nome, candidatos[0].get("nome") or nome)
    return tarefas, registros


def salvar_status(conf, registros, somente=None):
    crm = pasta_crm(conf)
    destino = dentro(crm, crm / "WhatsApp")
    destino.mkdir(parents=True, exist_ok=True, mode=0o700)
    nota = dentro(destino, destino / "Status da sincronização.md")
    linhas = ["# Status da sincronização do WhatsApp", "",
              "Última execução: " + datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S"), "",
              "Escopo: " + ("People/" + somente if somente else "todas as pessoas e grupos configurados") + ".", "",
              "Contas: " + ", ".join(conf["contas"]) + ". Integração opcional do Obsidian CRM, usando a CLI wa.", ""]
    nomes = {"ok": "OK", "parcial": "Parcial", "erro": "Erro", "pendente": "Pendente"}
    for r in sorted(registros, key=lambda r: (r["estado"] == "ok", r["rotulo"])):
        linhas.append(f"- {nomes[r['estado']]} · {r['rotulo']}: {r['mensagem']}")
    fd, tmp = tempfile.mkstemp(dir=destino, prefix=".status-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write("\n".join(linhas) + "\n")
        os.replace(tmp, nota)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def sincronizar(conf, motor, somente=None, previa=False, forcar=False):
    tarefas, registros = planejar(conf, motor.catalogo(conf["contas"]), somente)
    if previa:
        return {"previa": True, "tarefas": tarefas, "resultados": registros}
    if tarefas:
        # A CLI atualiza cada conta uma vez por lote, nunca uma vez por pessoa.
        resposta = motor.executar({"versao": 1, "forcar": forcar,
                                  "conversas": [{k: v for k, v in t.items() if k != "rotulo"} for t in tarefas]})
        por_ref = {r.get("ref"): r for r in resposta["resultados"]}
        if len(por_ref) != len(tarefas) or set(por_ref) != {t["ref"] for t in tarefas}:
            raise ErroIntegracao("O motor devolveu referências ausentes ou duplicadas; não confirmar atualização.")
        for t in tarefas:
            r = por_ref[t["ref"]]
            estado = r.get("estado")
            if estado not in ("ok", "erro", "parcial"):
                raise ErroIntegracao("Estado inválido na resposta do motor.")
            resultado = r.get("resultado")
            if estado == "erro":
                mensagem = r.get("erro", "Falha no motor.")
            elif estado == "parcial":
                mensagem = "Transcript preservado/atualizado com falhas de mídia ou transcrição; conferir pendências."
            elif resultado is None:
                mensagem = "Nada para exportar: nenhuma mensagem legível no recorte disponível."
            else:
                mensagem = "Sem alteração; leitura adiada." if resultado.get("sem_alteracoes") else "Atualizado."
                if resultado.get("sem_data"):
                    mensagem += f" {resultado['sem_data']} mensagens sem data ficaram de fora."
            registros.append({"estado": estado, "rotulo": t["rotulo"], "mensagem": mensagem})
    salvar_status(conf, registros, somente)
    return {"previa": False, "resultados": registros}
