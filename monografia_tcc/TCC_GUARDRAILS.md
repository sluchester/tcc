ESCOPO CANÔNICO
- Gateway que recebe um controle RF de código fixo na região de 433 MHz e solicita On/Off a um alvo Matter com LED.
- Implementação restrita a código fixo.
- Modulações ASK/OOK.
- ESP32 + CC1101.
- Integração por Matter/esp-matter.
- Cadastro A/B no console local e configurador USB adicional.
- Fluxo integrado demonstrado somente RF→Matter; gateway cliente OnOff e alvo ESP32 servidor.
- Matter Bridge com endpoints bridged e transmissão Matter→RF são trabalhos futuros.
- Rolling code NÃO faz parte da implementação.
- Rolling code pode aparecer como contextualização e trabalho futuro.

REGRAS DE EVIDÊNCIA
- Não inventar resultados.
- Não transformar hipótese em resultado.
- Não dizer que um artigo suporta uma afirmação sem verificar.
- Prioridade:
  1. artigos científicos;
  2. normas/especificações;
  3. documentação oficial de fabricante;
  4. fontes secundárias.
- Se não houver suporte: marcar necessidade de referência.

REGRAS DE COERÊNCIA
- Toda mudança de escopo deve ser propagada para:
  título;
  resumo;
  abstract;
  introdução;
  problema;
  objetivos;
  fundamentação;
  metodologia;
  desenvolvimento;
  resultados;
  conclusão.
- Não reutilizar afirmações antigas sobre fixed e rolling code.
- Não afirmar detecção automática de protocolo.
- Não afirmar funcionamento ainda não demonstrado experimentalmente.

REGRAS DE FIGURAS E TABELAS
- Toda figura/tabela deve ser citada no texto.
- Explicar sua finalidade.
- Explicar sua contribuição.
- Identificar autoria/fonte.
- Não usar figura meramente decorativa.

REGRAS DE RESULTADOS
- Separar:
  dado medido;
  dado calculado;
  especificação de fabricante;
  resultado de literatura;
  interpretação do autor.

REGRAS DE ESCRITA
- Uma seção por vez.
- Antes de escrever: verificar fontes.
- Depois de escrever: verificar se o texto não ficou muito curto ou resumido demais.
- Depois de escrever: verificar coerência com o escopo.
- Revisar afirmações quantitativas.
- Indicar onde uma referência adicional é necessária.
