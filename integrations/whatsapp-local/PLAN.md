# Separação da integração WhatsApp Local

Plano autorizado pelo Leandro em 26/11/2026. Integração opcional, fora do plugin compilado.

## Divisão

- WhatsApp Local possui fontes, contas, resolução de identidades, mídia, transcrição, exportação e trava.
- Esta integração possui leitura do contrato `crm/person`, escolha de contas/pessoas/grupos, destinos no cofre e nota de status.
- Comunicação exclusivamente pela CLI JSON v1 (`wa catalogo` e `wa lote`). Nenhum import de módulos internos do motor.

## Etapas e aceitação

1. Contrato público do motor: catálogo e lote sem `sync` ou CRM configurado. Testar JSON válido, ambiguidade, destino duplicado, período inválido, preservação e falhas parciais.
2. Integração aqui: construir pedidos pelo telefone/associação confirmada, gerar status e preservar múltiplas contas/números. Testar com cofre fictício e processo CLI real.
3. Migração: copiar somente opções da integração, sem credenciais; criar backups privados; retirar `sync.obsidian_crm` apenas depois de salvar o novo arquivo com sucesso. Repetir deve ser seguro.
4. Validar instalação limpa, travas, continuidade do histórico, ausência de escrita nas notas originais e rejeição de caminhos fora do CRM.
5. Migrar a configuração local e validar no cofre do Google Drive com backup. Não alterar o cofre de reserva no OneDrive.
6. Remover o módulo/configurador antigo, atualizar README/skills/diagrama e rodar regressão do motor e lint/test/build do plugin.

## Limites

Não implementar envios, UI no plugin, serviço contínuo, nova release ou push. Não alterar o agendamento `wa coletar`. Windows e renderização do plugin continuam sujeitos à validação nas plataformas correspondentes.

## Evidência da execução (26/11/2026)

- Etapa 1 concluída: CLI JSON v1 com catálogo e lote. 51 testes do motor passaram após retirar os testes que pertenciam ao CRM. Lote testa entrada via stdin, falha parcial, pasta divergente, validação antes de rede, preservação e atualização única por conta por chamada.
- Etapas 2–4 concluídas: 17 testes da integração passaram, incluindo processo CLI real com banco sintético, instalação nova, migração idempotente/com backup, falha de gravação, telefone internacional, múltiplas contas/números, ambiguidade, symlink externo e resultado parcial. Nenhum import dos módulos internos do motor.
- Etapa 5 concluída localmente: backup privado dos exports e do config anterior; seleção transferida para configuração própria. Sync completo: 19 resultados OK e 9 pendências de cadastro, sem erro/parcial. Sync por pessoa: dois resultados OK. As 87 notas de cadastro verificadas ficaram intactas, e nenhuma mensagem dos 18 históricos anteriores desapareceu.
- Etapa 6 concluída: módulo/configurador e testes específicos retirados do motor, README/skills/diagrama atualizados. A instrução local de continuidade de cliente que estava na skill do motor foi preservada e transferida para a skill da integração. Plugin CRM: lint, 98 testes e build passaram; sem mudança na UI/bundle.
- Ajuste operacional necessário: havia um LaunchAgent ativo chamando o antigo `wa sync`. Foi desativado, preservando plist/app e backup. O sync completo passou ao projeto CRM no Orca, a cada 30 min (15/45); a coleta do motor não foi modificada.
- Teste do agendamento: a primeira tentativa com agente não executou o comando por falta de cota do provedor, apesar de o Orca marcar completed. O caminho normal passou ao precheck. Rodada realmente agendada de 11h58 concluiu em 91 s, log código 0, 19 OK e 9 pendências, sem LLM. `skipped_precheck` é o estado esperado nesse caso.
- Segurança: caminhos de saída limitados ao CRM/WhatsApp, subprocesso sem shell, configuração/migração com allowlist e backups privados. Nenhuma credencial ou dado real de conversa adicionado aos repositórios.

## Limites de validação

Validação automática e smoke no Mac/cofre atual foram executados. Não representa teste em Windows/Linux, aceitação humana da UI ou uma release publicada. O agente que relata falhas no Orca depende de cota do provedor; a atualização normal pelo precheck não depende dela. Não houve push nem release.
