# Pontos a validar ou completar após a revisão de 24/11/2026

Este registro acompanha a implementação de [Mapeamento_Revisao_TCC_2026-11-24.md](Mapeamento_Revisao_TCC_2026-11-24.md). O fonte LaTeX foi ajustado para o protótipo **controle RF → gateway cliente OnOff → alvo Matter com LED**. As afirmações experimentais continuam condicionadas aos registros originais do autor. O diretório `codigos/` deste projeto não contém o firmware e o configurador citados no mapeamento; portanto, não foi possível conferir código, versões ou pinagem diretamente nesta revisão.

## Prioridade para fechar o texto

| Onde | O que você precisa validar, anexar ou escrever |
|---|---|
| `capitulos/resultados.tex`, seção de integração funcional; resumo, abstract e conclusão | Confirmar a planilha ou caderno das **50 tentativas em cada distância de 1, 3 e 5 m**, os 50 sucessos por condição e o critério usado para marcar sucesso. Arquivar registros individuais quando existirem. Informar data, distribuição A/B, orientação, obstáculos, duração e intervalo das pressões e se A/A e B/B entraram nas 50 tentativas. Até lá, os números permanecem identificados como contagens informadas pelo autor. |
| `capitulos/resultados.tex`, caracterização digital | Anexar log bruto do controle comercializado como EV1527, programa e versão de diagnóstico, número de amostras, códigos A/B e tempos-base. Confirmar por documentação ou inspeção física a identificação do CI se quiser chamar a unidade de EV1527 sem a ressalva “comercializado como”. Não inferir frequência de portadora a partir da sintonia do CC1101. |
| `capitulos/desenvolvimento.tex`, montagem e recepção | Inserir tabela de pinagem **da placa e do módulo comercial efetivamente usados**, fotografia ou esquema identificado, configuração de registradores do CC1101 e perfil de recepção. Registrar revisão/hash do firmware gravado, versões do ESP-IDF, esp-matter e bibliotecas da etapa de diagnóstico. Conferir no código os limiares de duas mensagens, 300 ms, 500 ms, GDO2 e a semântica de `lost_edges`. |
| `capitulos/desenvolvimento.tex`, configuração Matter | Arquivar logs de comissionamento on-network, Node IDs, endpoint 1, cluster OnOff, ACL do alvo e binding do gateway; remover credenciais e segredos da cópia pública. Confirmar os IDs `0x7283` e `0x5164` na bancada ensaiada. Identificar modelo/pinagem do ESP32 alvo e do LED. |
| `capitulos/resultados.tex`, cadastro e verificações | Registrar a sequência aprender→consultar→reiniciar→consultar; excluir→reiniciar→confirmar desabilitação; recadastrar. Separar o que foi visto no console da validação física pela GUI USB. Se a interface gráfica for chamada de validada, guardar teste de cadastro, consulta, exclusão e reconexão. |
| `capitulos/resultados.tex`, pressões repetidas | Informar quantas sequências A/A e B/B foram executadas. Se quiser provar que cada nova pressão foi recebida, parear logs de reconhecimento e de interação Matter; a permanência do LED, sozinha, mostra apenas o estado físico observado. |
| `capitulos/resultados.tex`, limitações | A instrumentação de latência ainda precisa de compilação, gravação e execução confirmadas na placa, além de CSVs reais e definição dos pontos de medição. Não há taxa medida de perda de quadros RF ou pacotes IP. Inserir métricas somente após coleta verificável. |
| `pretextuais/capa.tex`, `pretextuais/pretextuais.tex` e elementos institucionais | Confirmar o título final com o orientador, mês de entrega e itens obrigatórios da folha de aprovação e da ficha catalográfica segundo o IFSC. Atualizar resumo e abstract em conjunto caso qualquer resultado ou recorte mude. |

## Conferência editorial final

- Revisar o texto com o orientador, especialmente a distinção entre sucesso funcional observado no LED, resposta Matter e recepção individual de quadros RF.
- Conferir a bibliografia técnica com as versões exatas de software e especificações usadas na bancada. As entradas adicionadas descrevem fontes técnicas; elas não substituem a identificação do código e da configuração executados.
- Se a observação espectral histórica com o PPA Zap Pop 2 for necessária, colocá-la em apêndice separado, com parâmetros instrumentais. Ela foi retirada dos resultados centrais porque se refere a outra unidade.
- A versão PDF gerada nesta revisão é uma prévia para leitura. Regenerar depois de incluir registros, pinagem e elementos institucionais finais.
