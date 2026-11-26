# SPDX-FileCopyrightText: 2026 Leandro Garcia
# SPDX-License-Identifier: MIT
import json
import os
from pathlib import Path
import sqlite3
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from crm_whatsapp import gravar, ler, migrar
from integracao import ErroIntegracao, Motor, pasta_crm, planejar, sincronizar

JID = "111111111111111@lid"
GRUPO = "120363000000000001@g.us"


def conversa(jid=JID, nome="Fulana", grupo=False):
    return {"id": jid, "nome": nome, "grupo": grupo, "ultima": 1790000000}


def conta(nome="trabalho"):
    return {"nome": nome, "fonte": "wacli", "conversas": [conversa(), conversa(GRUPO, "Equipe", True)],
            "telefones": {"554891234567": [JID]}}


class MotorFalso:
    def __init__(self, cat):
        self.cat = cat
        self.pedidos = []

    def catalogo(self, contas):
        return self.cat

    def executar(self, pedido):
        self.pedidos.append(pedido)
        return {"versao": 1, "resultados": [{"ref": t["ref"], "estado": "ok", "resultado": {"mensagens": 1}}
                                           for t in pedido["conversas"]]}


class Cenario(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.vault = self.base / "Cofre com espaços"
        plugin = self.vault / ".obsidian/plugins/crm/data.json"
        plugin.parent.mkdir(parents=True)
        gravar(plugin, {"crmRoot": "14 - CRM"})
        self.people = self.vault / "14 - CRM/People"
        self.people.mkdir(parents=True)
        self.pessoa("Fulana de Tal", "48991234567")
        self.conf = {"versao": 1, "vault": str(self.vault), "contas": ["trabalho"], "dias": 30,
                     "grupos": [{"conversa": GRUPO, "nome": "Projeto"}]}
        self.cat = {"versao": 1, "contas": [conta()]}

    def pessoa(self, nome, tel):
        (self.people / (nome + ".md")).write_text(f'---\ntype: crm/person\nphone: "{tel}"\n---\nNotas preservadas.\n', encoding="utf-8")


class Integracao(Cenario):
    def test_planeja_pessoa_grupo_e_pasta_atual(self):
        tarefas, registros = planejar(self.conf, self.cat)
        self.assertEqual([t["rotulo"] for t in tarefas], ["People/Fulana de Tal", "Group/Projeto"])
        self.assertEqual(registros, [])
        self.assertTrue(tarefas[0]["destino"].endswith("14 - CRM/WhatsApp/People"))
        self.assertEqual(tarefas[0]["conversa"], JID)

    def test_multiplas_contas_e_numero_antigo_confirmado(self):
        self.conf["contas"].append("pessoal")
        self.cat["contas"].append(conta("pessoal"))
        self.conf["pessoas"] = {"Fulana de Tal": "222@lid"}
        self.cat["contas"][0]["conversas"].append(conversa("222@lid", "Outra conversa confirmada"))
        ts, _ = planejar(self.conf, self.cat)
        self.assertEqual([t["rotulo"] for t in ts[:3]], ["People/Fulana de Tal", "People/Fulana de Tal (+55 48 99123-4567)",
                                                         "People/Fulana de Tal (pessoal)"])
        self.assertEqual(ts[0]["conversa"], "222@lid")

    def test_nao_associa_por_nome_nem_por_telefone_ambiguo(self):
        self.cat["contas"][0]["telefones"]["554891234567"].append("222@lid")
        self.cat["contas"][0]["conversas"].append(conversa("222@lid"))
        ts, rs = planejar(self.conf, self.cat)
        self.assertFalse(any(t["rotulo"].startswith("People/") for t in ts))
        self.assertTrue(any("Mais de uma conversa" in r["mensagem"] for r in rs))
        self.cat["contas"][0]["telefones"] = {}
        ts, rs = planejar(self.conf, self.cat)
        self.assertFalse(any(t["rotulo"].startswith("People/") for t in ts))

    def test_conta_indisponivel_e_sem_telefone_viram_pendencia(self):
        self.pessoa("Sem telefone", "")
        self.cat["contas"][0] = {"nome": "trabalho", "erro": "offline"}
        ts, rs = planejar(self.conf, self.cat)
        self.assertFalse(ts)
        self.assertTrue(any(r["estado"] == "erro" for r in rs))

    def test_previas_e_pessoa_especifica_nao_exportam_grupos(self):
        motor = MotorFalso(self.cat)
        r = sincronizar(self.conf, motor, "Fulana de Tal", previa=True)
        self.assertEqual(len(r["tarefas"]), 1)
        self.assertEqual(motor.pedidos, [])
        self.assertFalse((self.vault / "14 - CRM/WhatsApp").exists())

    def test_sync_so_escreve_whatsapp_e_anota_escopo(self):
        nota = self.people / "Fulana de Tal.md"
        antes = nota.read_bytes()
        sincronizar(self.conf, MotorFalso(self.cat), somente="Fulana de Tal")
        self.assertEqual(nota.read_bytes(), antes)
        status = self.vault / "14 - CRM/WhatsApp/Status da sincronização.md"
        self.assertIn("Escopo: People/Fulana de Tal", status.read_text())
        self.assertEqual(status.stat().st_mode & 0o777, 0o600)

    def test_saida_do_crm_e_symlink_externo_recusados(self):
        c = dict(self.conf, pasta_crm="../../fora")
        with self.assertRaises(ErroIntegracao):
            pasta_crm(c)
        fora = self.base / "fora"
        fora.mkdir()
        (self.vault / "14 - CRM/WhatsApp").symlink_to(fora, target_is_directory=True)
        with self.assertRaises(ErroIntegracao):
            planejar(self.conf, self.cat)

    def test_nomes_que_colidem_nao_misturam_pastas(self):
        self.pessoa("Fulana#de Tal", "11988887777")
        self.pessoa("Fulana-de Tal", "11977776666")
        c = self.cat["contas"][0]
        c["conversas"] += [conversa("222@lid"), conversa("333@lid")]
        c["telefones"].update({"5511988887777": ["222@lid"], "5511977776666": ["333@lid"]})
        with self.assertRaises(ErroIntegracao):
            planejar(self.conf, self.cat)

    def test_migracao_com_backup_sem_segredos_idempotente(self):
        origem, destino = self.base / "wa.json", self.base / "integracao.json"
        antigo = {k: v for k, v in self.conf.items() if k not in ("versao", "dias")}
        dados = {"conta_padrao": "trabalho", "contas": {"trabalho": {"fonte": "wacli"}},
                 "segredo": "NUNCA-COPIAR", "sync": {"dias": 14, "obsidian_crm": antigo,
                 "conversas": [{"conversa": "Outra"}]}}
        gravar(origem, dados)
        migrar(origem, destino)
        self.assertFalse(destino.exists())
        migrar(origem, destino, confirmado=True)
        self.assertNotIn("NUNCA-COPIAR", destino.read_text())
        self.assertNotIn("obsidian_crm", ler(origem)["sync"])
        self.assertEqual(ler(origem)["sync"]["conversas"], dados["sync"]["conversas"])
        self.assertEqual(ler(destino)["dias"], 14)
        backups = list(self.base.glob("wa.json.*.bak"))
        self.assertEqual(len(backups), 1)
        self.assertEqual(ler(backups[0]), dados)
        antes = origem.read_bytes()
        migrar(origem, destino, confirmado=True)
        self.assertEqual(origem.read_bytes(), antes)

    def test_instalacao_nova_sem_config_do_motor_e_reconfiguracao(self):
        from crm_whatsapp import main
        destino = self.base / "nova-integracao.json"
        args = ["--config", str(destino), "configurar", "--vault", str(self.vault),
                "--contas", "trabalho", "--confirmado"]
        self.assertEqual(main(args), 0)
        conf = ler(destino)
        self.assertNotIn("wa_config", conf)
        conf.update(dias=14, pessoas={"Fulana de Tal": JID})
        gravar(destino, conf)
        self.assertEqual(main(args), 0)
        self.assertEqual(ler(destino)["dias"], 14)
        self.assertEqual(ler(destino)["pessoas"], conf["pessoas"])

    def test_destino_diferente_nao_e_sobrescrito(self):
        origem, destino = self.base / "wa.json", self.base / "integracao.json"
        gravar(origem, {"contas": {"trabalho": {}}, "sync": {"obsidian_crm": self.conf}})
        gravar(destino, {"outro": True})
        with self.assertRaises(ErroIntegracao):
            migrar(origem, destino, confirmado=True)
        self.assertIn("obsidian_crm", ler(origem)["sync"])

    def test_cliente_nao_usa_shell_ou_imports_do_motor(self):
        from types import SimpleNamespace
        with patch("integracao.subprocess.run", return_value=SimpleNamespace(
                returncode=0, stdout='{"versao":1,"contas":[]}')) as run:
            Motor("/caminho com espaços/wa").catalogo(["trabalho; echo nao"])
        self.assertEqual(run.call_args.args[0], ["/caminho com espaços/wa", "catalogo", "--contas", "trabalho; echo nao"])
        self.assertNotIn("shell", run.call_args.kwargs)

    def test_numero_internacional_nao_ganha_55(self):
        self.pessoa("Contato internacional", "+14155550100")
        self.cat["contas"][0]["conversas"].append(conversa("444@lid", "Internacional"))
        self.cat["contas"][0]["telefones"]["14155550100"] = ["444@lid"]
        tarefas, _ = planejar(self.conf, self.cat)
        self.assertTrue(any(t["conversa"] == "444@lid" for t in tarefas))

    def test_falha_ao_gravar_novo_config_preserva_antigo(self):
        origem, destino = self.base / "wa.json", self.base / "integracao.json"
        gravar(origem, {"contas": {"trabalho": {}}, "sync": {"obsidian_crm": self.conf}})
        antes = origem.read_bytes()
        with patch("crm_whatsapp.gravar", side_effect=OSError("sem espaço")):
            with self.assertRaises(OSError):
                migrar(origem, destino, confirmado=True)
        self.assertEqual(origem.read_bytes(), antes)

    def test_parcial_nao_e_marcado_como_ok(self):
        motor = MotorFalso(self.cat)
        motor.executar = lambda p: {"versao": 1, "resultados": [
            {"ref": t["ref"], "estado": "parcial", "resultado": {"falhas_download": 1}} for t in p["conversas"]]}
        r = sincronizar(self.conf, motor)
        self.assertTrue(all(i["estado"] == "parcial" for i in r["resultados"]))
        status = (self.vault / "14 - CRM/WhatsApp/Status da sincronização.md").read_text()
        self.assertIn("Parcial", status)

    def test_resultado_omitido_nao_e_atualizado(self):
        motor = MotorFalso(self.cat)
        motor.executar = lambda _: {"versao": 1, "resultados": []}
        with self.assertRaises(ErroIntegracao):
            sincronizar(self.conf, motor)


@unittest.skipUnless(os.environ.get("WHATSAPP_LOCAL_CLI"), "Defina WHATSAPP_LOCAL_CLI para testar com o motor real")
class CliReal(Cenario):
    def test_fluxo_subprocesso_com_banco_sintetico_e_historico(self):
        store = self.base / "espelho"
        store.mkdir()
        con = sqlite3.connect(store / "wacli.db")
        con.executescript("""
            create table chats (jid text, kind text, name text, last_message_ts integer);
            create table contacts (jid text, phone text, push_name text, full_name text, first_name text, business_name text, system_name text);
            create table contact_aliases (jid text, alias text);
            create table messages (chat_jid text, msg_id text, sender_jid text, sender_name text, ts integer,
               from_me integer, text text, display_text text, media_type text, media_caption text, filename text,
               mime_type text, file_length integer, local_path text, direct_path text, media_unavailable_at integer,
               revoked integer, reaction_to_id text, deleted_at integer);
            insert into chats values ('111111111111111@lid', 'dm', 'Fulana', 1790000000);
            insert into contacts values ('111111111111111@lid', '554891234567', null, 'Fulana', null, null, null);
            insert into messages (chat_jid,msg_id,ts,from_me,text) values ('111111111111111@lid','M1',1790000000,0,'histórico preservado');
        """)
        con.commit()
        con.close()
        fake = self.base / "wacli"
        fake.write_text("#!/bin/sh\nexit 0\n")
        fake.chmod(0o755)
        cfg = self.base / "wa.json"
        gravar(cfg, {"dados": str(self.base / "cache"), "contas": {
            "trabalho": {"fonte": "wacli", "store": str(store), "executavel": str(fake)}}, "conta_padrao": "trabalho"})
        conf = dict(self.conf, grupos=[])
        motor = Motor(os.environ["WHATSAPP_LOCAL_CLI"], str(cfg))
        antes = (self.people / "Fulana de Tal.md").read_bytes()
        r = sincronizar(conf, motor)
        self.assertEqual(r["resultados"][0]["estado"], "ok")
        arquivo = self.vault / "14 - CRM/WhatsApp/People/Fulana de Tal/Mensagens.json"
        self.assertEqual(ler(arquivo)[0]["wid"], "M1")
        con = sqlite3.connect(store / "wacli.db")
        con.execute("delete from messages")
        con.commit()
        con.close()
        sincronizar(conf, motor, forcar=True)
        self.assertEqual(ler(arquivo)[0]["wid"], "M1")
        self.assertEqual((self.people / "Fulana de Tal.md").read_bytes(), antes)
