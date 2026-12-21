# Pacote documental — desenvolvimento do Gateway RF→Matter

Preparado em 24/11/2026 para Luan de Barros Conceição.

## Ordem de leitura

1. `Cronologia_Tecnica_Desenvolvimento_TCC_2026-11-24.md`: 42 marcos recuperáveis, explicações técnicas, interpretação dos logs, catálogo dos códigos e relação com a monografia atual.
2. `Instrucoes_Codex_Coleta_TCC_2026-11-24.md`: tarefa pronta para recuperar os fontes finais e o histórico ainda ausente no computador do autor.
3. `anexos/Indice_Evidencias_Logs.csv`: eventos selecionados com arquivo e linha original.
4. `anexos/Interacoes_Matter_Log_Funcional.csv`: 46 exchanges de L4, separados por origem identificável e com resposta/status/callback.
5. `anexos/Resumo_Documental_Logs.json`: hashes dos quatro logs, intervalos de timestamps host e contagens documentais.
6. `anexos/Inventario_Fontes_Referencia.csv`: 40 arquivos de referência preservados com hash.
7. `fontes_referencia/`: cópias desses fontes e registros de validação, anteriores à recuperação do projeto local.

## Estado dos códigos preservados

Os fontes de referência permitem estudar a estrutura e as decisões da implementação. **Eles não constituem um firmware final pronto para gravar nem substituem os arquivos efetivamente compilados no computador do autor.**

Em particular:

- o `rf_adapter.cpp` inicial ainda contém uma construção de `CommandPathParams` posteriormente corrigida no ambiente do autor;
- o `rf_profile.h` dentro do overlay inicial contém um bloqueio intencional `#error`; o perfil gerado disponível foi preservado separadamente em `fontes_referencia/rf_profile.h`;
- os preparadores iniciais não incorporam necessariamente as correções locais de manifesto, configuração e partições;
- o configurador tem testes host documentados, mas não possui confirmação inequívoca de validação física pela GUI;
- a instrumentação posterior de desempenho não foi incluída como fonte funcional neste pacote; seu estado é descrito no dossiê.

Não executar os preparadores nem regravar os dispositivos apenas para usar este material. O roteiro Codex é uma coleta de leitura, não uma instalação.

## Dados e limites

O conjunto analisado não contém a exportação integral de todas as conversas desde 30/10. Datas e interações ausentes estão marcadas para recuperação. Os logs originais e o PDF não foram modificados. O pacote não reproduz esses logs completos, pois podem conter informações de configuração que não devem ser publicadas.

As 46 interações Matter do arquivo funcional não equivalem a 46 pressões RF: há seis ações de console, 13 linhas PRESS íntegras e 27 origens não reconstruídas com segurança. A tabela não é a planilha das 150 tentativas por distância informadas pelo autor.

## Reprodução da extração documental

O script `anexos/extrair_evidencias.py` foi escrito em 24/11/2026 para esta análise. Requer Python 3.9+ com suporte a `zoneinfo`; não depende de bibliotecas externas. Ele lê os quatro logs pelos nomes originais e escreve os índices em outra pasta:

```text
python3 extrair_evidencias.py CAMINHO_DOS_LOGS NOVA_PASTA_DE_SAIDA
```

O script não acessa hardware, rede ou porta serial. Não mede latência física nem recupera conteúdo corrompido. Os timestamps do computador são convertidos para America/Sao_Paulo; tempos relativos e datas de compilação permanecem distintos de datas de ensaio.

O arquivo `anexos/Manifesto_Pacote_SHA256.csv` permite conferir a integridade dos componentes do pacote, excluindo o próprio manifesto. Alterações posteriores exigem atualizar a versão documental e seus hashes.
