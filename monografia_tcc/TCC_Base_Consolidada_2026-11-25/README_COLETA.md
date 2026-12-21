# Coleta documental — Gateway RF→Matter

Coleta de 25/11/2026, sem compilar, instalar, gravar, abrir porta serial ou alterar projetos/dispositivos. Os arquivos de entrada e os projetos originais foram preservados; a atualização da cronologia está nesta nova pasta.

Leia `Relatorio_Implementacao_Encontrada.md` e `Cronologia_Tecnica_Desenvolvimento_TCC_2026-11-25.md`. O relatório identifica revisões, parâmetros finais, diferenças, registros recuperados e limites. `Pendencias_Documentais.md` distingue as lacunas remanescentes.

- `fontes/gateway_funcional/`: melhor V2 local recuperada, sem hooks de métricas; inclui backup anterior à correção da API.
- `fontes/alvo_led/` e `fontes/matter_sem_rf/`: alvo e exemplo Matter de base.
- `fontes/diagnosticos_spi_rf/`: SPI local a 100 kHz e diagnóstico RF.
- `fontes/configurador_usb/`: configurador anterior às métricas.
- `fontes/instrumentacao_posterior/`: V4 separada, sem build/execução física confirmados.
- `configuracoes/`: sdkconfig, manifestos/locks, partições e metadados pertinentes revistos; seleção dos comandos de compilação de main.
- `logs_selecionados/`: registros históricos, com campos sensíveis retirados e linhas preservadas.
- `referencias_sdk/`: versão, consultas Git, mudanças locais, artefatos existentes e trechos upstream identificados.
- `comparacoes/`: hashes, comparação dos ZIPs e diffs de referências/locais.
- `documentacao_base/`: documentação recebida, preservada separadamente da revisão atual.

`Inventario_Arquivos.csv` descreve cada original copiado. `Manifesto_SHA256.csv` cobre a entrega, exceto o próprio manifesto. `Conferencia_Final.json` registra a verificação; o ZIP e seu hash ficam ao lado da pasta. `Indice_Evidencias_Novas.csv` e `Correlacao_L4_Log_Local.csv` permitem localizar os registros novos e evitar dupla contagem. O CSV de cronologia preserva os IDs E00–E41, atualiza as evidências e acrescenta marcos; não pretende ser exportação das mensagens ausentes.

Os ELF existentes coincidem com os identificadores declarados nos binários e com os prefixos de L2/L3/L4. A correspondência exata de todos os fontes atuais aos bytes compilados não pôde ser certificada. O firmware residente hoje nas placas não foi lido. O material revisado destina-se à documentação; redações podem impedir o uso direto de exemplos/configurações, e nada deve ser executado apenas para examinar o pacote.

Revisão de compartilhamento: SSID/senha, PIN/pareamento/QR, dados de comissionamento e imagem SPI. Não se coletou o conteúdo de chip-tool-tcc, NVS, chaves, ambientes ou histórico pessoal. A inspeção automática não garante ausência de todos os segredos; linhas corrompidas foram mantidas e não reconstruídas. Veja os campos redigidos e os limites no relatório.
