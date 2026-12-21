# Estado da implementação dos comentários da monografia V2

**Registro histórico de 23/11/2026.** A revisão posterior de 24/11/2026 alterou o escopo do protótipo e incorporou os ensaios funcionais informados pelo autor. Para a situação atual, consulte [Mapeamento_Revisao_TCC_2026-11-24.md](Mapeamento_Revisao_TCC_2026-11-24.md) e [PENDENCIAS-VALIDACAO-TCC-2026-11-24.md](PENDENCIAS-VALIDACAO-TCC-2026-11-24.md).

Em 23/11/2026, os **69 IDs de proposta aberta** foram tratados nos arquivos `.tex`. A redação, a estrutura, as referências verificáveis, a tabela de requisitos e quatro figuras foram incorporadas. Os **12 IDs de alteração direta** já haviam sido aplicados anteriormente e continuam identificados no [mapa original](MAPA-COMENTARIOS-MONOGRAFIA-V2.md).

## Itens que exigem dados para a redação final

| IDs | Situação atual | Dado necessário para concluir |
|---|---|---|
| 3.1 e 3.4 | Resumo e *abstract* foram condensados e iniciados pelo objeto do estudo. Mantêm tempo prospectivo e não apresentam resultados. | Número de ensaios, taxas de sucesso, latências, principal limitação observada e conclusão experimental para redigir o resumo final no passado. |
| 12.12 e 24.1 | A frequência nominal de 433,92 MHz saiu da fundamentação; a metodologia define critérios para o dispositivo final sem afirmar que o PPA usa código fixo. | Modelo final escolhido, documentação e evidência de código fixo, frequência nominal e papel definitivo do PPA Zap Pop 2. |
| 25.1 | O registro preliminar de 433,968 MHz foi movido para `capitulos/resultados.tex` e identificado como preliminar. | Parâmetros do analisador, antenas, distância, número de capturas e registros brutos para discutir a medição sem extrapolá-la. |
| 31.1 | A metodologia separa emissão do comando e confirmação física; ainda não informa desempenho. | Tentativas e sucessos de cada fluxo, observação física do receptor e tempos medidos. |

Até esses dados existirem, o capítulo de resultados apresenta somente a observação preliminar já presente no texto anterior. Não há taxa de sucesso, latência ou confirmação de execução física inventada.

## Aplicações por conjunto de IDs

| Parte | IDs tratados | Arquivos principais |
|---|---|---|
| Resumo e introdução | 3.1–3.4; 7.8–7.9; 8.9–8.10; 9.3; 9.6–9.9 | `pretextuais/pretextuais.tex`, `capitulos/capitulo1.tex` |
| Fundamentação e fontes | 11.6–11.10; 12.11–12.14; 13.5; 13.7–13.9; 14.5–14.6; 15.5; 16.5–16.6; 17.10–17.12; 18.8–18.9; 19.1–19.2 | `capitulos/capitulo2.tex`, `referencias.bib` |
| Método e componentes | 20.2; 20.4; 21.1–21.4; 22.1–22.3; 23.1–23.2; 24.1–24.4; 25.1 | `capitulos/capitulo3.tex`, `capitulos/resultados.tex` |
| Arquitetura e avaliação | 26.1–26.5; 27.1; 28.6; 28.8; 29.1–29.3; 31.1–31.4 | `capitulos/capitulo3.tex`, `monografia.tex` |

As figuras representam o método e a arquitetura planejados; não são evidência de que o protótipo já executou os fluxos. A seção de resultados e o resumo final precisam ser revisitados após os ensaios.
