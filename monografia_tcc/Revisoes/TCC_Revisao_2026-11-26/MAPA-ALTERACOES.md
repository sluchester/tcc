# Mapa das alterações — revisão de 26/11/2026

Esta entrega parte da cópia do projeto LaTeX existente e da pasta `TCC_Base_Consolidada_2026-11-25`. Os arquivos originais dessas duas fontes não foram modificados. As alterações abaixo estão incorporadas ao texto, não são apenas recomendações.

| Seção | Alteração aplicada | Motivo e limite |
|---|---|---|
| 3 — Metodologia | Separei fonte, log de execução, observação visual e contagem relatada; explicitei a ausência de identificador comum entre eventos. | Impede usar um log Matter como registro individual dos 150 ensaios. |
| 3 — Componentes | Incluí mapeamento lógico dos GPIOs do gateway e do alvo. | Montagem física, antena e resistor continuam sem confirmação fotográfica. |
| 3 — Escolha do controle | Acrescentei a justificativa da família EV1527: distinção entre frequência e codificação, comparação técnica delimitada com PT2262, adequação aos dois botões e exemplos documentados de produtos brasileiros. | Catálogos e manuais não medem participação de mercado; o controle ensaiado não teve o CI físico identificado. |
| 4.1 — Montagem e verificação | Descrevi o diagnóstico SPI de 100 kHz, registrador 0x09, alternância 0x5A/0xA5 e 1000 comparações; diferenciei o SPI integrado de 1 MHz. | A captura mostra dez comparações e o resumo 1000/0, sem validar 1000 operações a 1 MHz. |
| 4.1 — Diagnóstico RF | Identifiquei Arduino, bibliotecas, geração do perfil, 47 registradores e limites da frequência calculada. | Não há medição independente da portadora nem captura RX original completa. |
| 4.2 — Recepção | Documentei os códigos A/B, T=333 µs, símbolos, tolerâncias, ISR, filas, tarefa, descarte e filtro. | São parâmetros do fonte recuperado, não estatística de perdas RF. |
| 4.3 — Cadastro | Descrevi namespace/chaves da NVS, commit, defaults, exclusão com zeros e janela de 30 s. | A sequência completa de persistência após reinício continua pendente. |
| 4.3 — Configurador | Expliquei protocolo de confirmação por `LEARN_SAVED` e consulta posterior; reconheci sessão parcial com hardware. | Telas, gravação de A na sessão e exclusão pela GUI não estão integralmente comprovadas. |
| 4.4 — Matter | Acrescentei ordem de inicialização, endpoint, binding, driver herdado e callback GPIO21 do alvo. | Fonte e registros de execução têm alcances distintos. |
| 4.5 — Integração | Diferenciei enfileiramento, status Matter, `ACTUATE` e observação visual; esclareci On/Off em pressões repetidas. | Não há medição elétrica/óptica independente do LED. |
| 5 — Resultados | Incluí N4 (SPI), R1 (códigos), N3 (quatro atuações do commissioner), L3/L4 e sobreposição L4–N1. | Eventos isolados ou de origem incerta não foram somados aos 150 ensaios relatados. |
| 5 — Cadastro/GUI | Substituí a antiga lacuna genérica pelos registros parciais N1/N2 e pelas lacunas específicas restantes. | Não converti recadastro em demonstração integral da persistência. |
| 5 — Limitações | Registrei que a instrumentação V4 está separada da V2 funcional. | Sem métricas físicas ou latência medida. |
| 6 — Conclusão | Ajustei a síntese às evidências e aos trabalhos futuros prioritários. | Mantido o resultado agregado como relato do autor. |
| Apêndice | Acrescentei identificadores de evidência, procedência do código e limite dos hashes de build. | Metadados associam artefatos históricos; não identificam o flash atual. |

## Arquivos modificados

`capitulos/capitulo3.tex`, `capitulos/desenvolvimento.tex`, `capitulos/resultados.tex`, `capitulos/conclusao.tex`, `monografia.tex` e `referencias.bib`. Foram acrescentados `capitulos/apendice_rastreabilidade.tex` e a captura SPI em `evidencias/`. A matriz e as pendências abaixo acompanham esta cópia.
