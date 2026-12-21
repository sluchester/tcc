# Base consolidada — Gateway RF→Matter

Revisão documental de 25/11/2026, após o retorno da coleta local feita pelo Codex.

## Comece por estes arquivos

1. `Parecer_Consolidacao_TCC_2026-11-25.md`: resultado da conferência, evidências novas, limites e parágrafos sugeridos para a monografia.
2. `Cronologia_Tecnica_Desenvolvimento_TCC_2026-11-25_V3.md`: cronologia completa em revisão documental 3, com os 52 marcos recuperáveis E00–E51.
3. `revisao_chat/Matriz_Rastreabilidade_Implementacao.csv`: 20 afirmações relacionadas às fontes, localizações, seções do TCC e limites.
4. `Relatorio_Implementacao_Encontrada.md`: relatório original da coleta local, preservado.

## Preservação e nomenclatura

Os 269 arquivos do ZIP recebido foram preservados sem alteração. Isso inclui o relatório original, a cronologia documental 2, os fontes e os logs selecionados. A revisão 3 e este parecer são acréscimos, sem modificar códigos ou resultados históricos.

Os rótulos de software V0–V4 indicam diagnósticos, Matter sem RF, RF→Matter, configurador e instrumentação. “Revisão documental 3” não significa firmware novo e não se confunde com a GUI V3.

Nesta revisão, CMP1/CMP2 identificam as comparações de fontes/ZIPs, evitando confusão com os antigos registros D1/D2 de validação de entregas. O relatório local original preserva sua nomenclatura original.

## Conferência

`Manifesto_SHA256.csv` é o manifesto recebido da coleta, com 268 entradas. `Manifesto_Consolidado_SHA256.csv` cobre todos os arquivos desta base, exceto ele próprio. Os resultados da conferência estão em `revisao_chat/Verificacao_Independente_Coleta.json`.

Os hashes das cópias e do manifesto recebido foram recalculados sem divergências. Os ELF/BIN não estão no pacote: a coincidência de seus hashes completos é um resultado registrado pela coleta local, cotejado aqui com os metadados e prefixos dos logs. Os originais na máquina do autor e a flash dos dispositivos não foram acessados nesta revisão.

L1–L4 originais e `monografia(1).pdf` permanecem no acervo da conversa e foram usados no cotejo documental. Eles não foram adicionados em formato bruto a este pacote; em particular, logs completos podem conter dados de configuração. As cópias selecionadas da coleta local permanecem em `logs_selecionados/`.

Não compilar, instalar ou gravar os fontes apenas para ler esta documentação. Configurações e exemplos podem ter campos redigidos para compartilhamento. Este material registra evidências existentes; não representa nova execução experimental.
