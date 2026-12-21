# Continuidade do TCC em outro computador

Este diretório é o projeto ativo da monografia **Gateway Matter 433 MHz**. O repositório Git tem a pasta `monografia_tcc/` na raiz do checkout. Após clonar `https://github.com/sluchester/tcc.git`, entre nessa pasta. O arquivo `monografia.pdf` é a prévia compilada do estado atual; `monografia.tex`, `capitulos/`, `pretextuais/`, `referencias.bib`, `ifscthesis.cls` e `imagens/` são os fontes para continuar a redação. Edite os fontes e gere novamente o PDF após qualquer mudança.

## Retomar no Codex

A conversa original foi exportada como texto em `Revisoes/TRANSCRICAO-CONVERSA-CODEX.md`. O arquivo preserva as mensagens visíveis, mas não reabre o mesmo thread local nem reproduz chamadas de ferramentas. No Codex do novo computador, abra um chat na pasta `monografia_tcc/` e envie: “Estou retomando o TCC Gateway Matter 433 MHz após trocar de computador. Leia `CONTINUIDADE-OUTRO-COMPUTADOR.md`, `TCC_GUARDRAILS.md` e, quando precisar do histórico de decisões, `Revisoes/TRANSCRICAO-CONVERSA-CODEX.md`. Confira o estado atual do Git e dos arquivos antes de propor mudanças. Não trate fontes recuperados como prova de execução em bancada.”

## Mapa dos materiais

| Caminho | Conteúdo e uso |
| --- | --- |
| `monografia.tex`, `capitulos/`, `pretextuais/`, `referencias.bib`, `ifscthesis.cls`, `imagens/` | Monografia ativa em LaTeX, bibliografia, classe e figuras. |
| `monografia.pdf` | Prévia compilada do texto ativo, incluindo a subseção sobre SmartRC-CC1101 e rc-switch. |
| `codigos/revisao_recuperada/` | Cópias documentais dos fontes citados no capítulo de desenvolvimento. A pasta isolada não é um projeto de firmware compilável. Consulte seu `LEIA-ME.md`. |
| `TCC_Base_Consolidada_2026-11-25/` | Dossiê de fontes, configurações, logs selecionados, cronologia, manifestos de integridade e limites das evidências. Comece por `LEIA_REVISAO_ATUAL.md` e `README_COLETA.md`. |
| `Revisoes/` | PDFs recebidos, comentários do orientador, mapas de mudanças, propostas, pendências e cópia da revisão anterior. O arquivo `MAPEAMENTO-CODIGO-DESENVOLVIMENTO-2026-11-29.md` relaciona texto e fontes. |
| `evidencias/` | Evidência documental complementar usada na revisão. |
| `TCC_GUARDRAILS.md` | Escopo científico e regras para não transformar hipótese ou código em resultado experimental. |

Os fontes mais próximos da implementação estão em `TCC_Base_Consolidada_2026-11-25/fontes/`: `diagnosticos_spi_rf/` para SPI, recepção RF e perfil; `gateway_funcional/` para a integração RF→Matter; `alvo_led/` para o servidor OnOff; `configurador_usb/` para cadastro e exclusão; e `instrumentacao_posterior/` para a instrumentação ainda não demonstrada em bancada. Leia `TCC_Base_Consolidada_2026-11-25/LEIA_REVISAO_ATUAL.md` antes de atribuir resultados a esses arquivos. O pacote registra uma coleta e não comprova que os mesmos binários estejam gravados nas placas.

O pacote também preserva `documentacao_base/fontes_referencia/research/captura_rf_bancada.log`, com as linhas documentais `SAVED` e `REGS` usadas para reconstruir o perfil. O arquivo `logs_selecionados/teste1-bancada.log` está vazio no pacote recebido; sua presença conserva a estrutura original, mas não acrescenta observações experimentais.

## Estado científico que deve ser preservado

O recorte demonstrado é **controle RF de código fixo → ESP32/CC1101 → gateway cliente Matter OnOff → alvo ESP32 com LED**. O controle foi comercializado como EV1527. A SmartRC-CC1101 configurou e inspecionou o rádio no diagnóstico Arduino; a rc-switch interpretou pulsos nesse diagnóstico. O gateway ESP-IDF usa código próprio na etapa integrada. A transmissão Matter→RF, uma Bridge Matter formal e suporte a rolling code são trabalhos futuros. Não atribua à configuração nominal de 433,92 MHz uma medição da portadora. Os registros preservados não demonstram a execução dos comandos locais de transmissão `txa`/`txb`.

## Próximas validações

Leia `Revisoes/PENDENCIAS-VALIDACAO-TCC-2026-11-24.md`, `Revisoes/TCC_Revisao_2026-11-26/PENDENCIAS-PARA-VALIDACAO.md` e `TCC_Base_Consolidada_2026-11-25/Pendencias_Documentais.md`. As prioridades são confirmar os dados brutos dos ensaios funcionais, os logs de cadastro e comissionamento, a identidade física do controle e o pinout da montagem, além de coletar latências apenas após executar a instrumentação na placa. Revise também os elementos institucionais da capa, folha de aprovação, ficha catalográfica, resumo e abstract antes da entrega. Credenciais e dados de pareamento não devem ser incluídos em novos registros publicados.

## Compilação e dependências

Para editar a monografia, instale uma distribuição TeX com LuaLaTeX, BibTeX e os pacotes usados por `ifscthesis.cls`/`abntex2`. Execute a compilação a partir desta pasta para que os caminhos de imagens e códigos relativos funcionem. Os scripts `compile.sh`, `run-bibtex.sh` e `fix-bibtex.sh` documentam o fluxo usado em ambiente shell; `PORQUE-NAO-COMPILE-SH.md` explica a receita do LaTeX Workshop. No Windows, é possível invocar LuaLaTeX e BibTeX diretamente no terminal. O PDF versionado permite retomar a leitura mesmo antes de configurar o ambiente TeX. Os subdiretórios `tmp/` contêm saídas transitórias de verificações locais e não são necessários para continuar o trabalho.

Os SDKs completos, ambiente ESP-IDF/esp-matter, ferramentas PlatformIO, `chip-tool`, placas físicas, conteúdo da flash, NVS e logs integrais que não foram incluídos no dossiê terão de ser obtidos ou reconstruídos no novo computador. Os caminhos e revisões dos SDKs recuperados estão em `TCC_Base_Consolidada_2026-11-25/referencias_sdk/ORIGEM.md`; os arquivos nessa pasta são referências selecionadas, não uma instalação de SDK.
