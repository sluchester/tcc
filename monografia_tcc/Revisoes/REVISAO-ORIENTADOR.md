# Checklist de revisão — Proposta de TCC

Gerado a partir das **180 anotações** do arquivo `Proposta de TCC - LUAN DE BARROS - 2025-2 - Revisada.pdf` (revisor: Prof. Carlyle Camara Santos Junior — rodadas de 25/04/2026 e 27/06/2026).

Cada item traz: **linha no `.tex`** · página do PDF · tipo de marcação · trecho marcado · o que o orientador pediu.

> **Atenção — números de linha.** Foram calculados contra o estado atual dos arquivos. Conforme você for editando, as linhas abaixo saem de sincronia; use o *trecho marcado* como âncora de busca.

## ✅ Status da aplicação

**Aplicado em 16/08/2026.** Dos 167 itens, **162 foram resolvidos no código** e 5 seguem abertos
(marcados com `> PENDENTE` ou `> PARCIAL` logo abaixo do item).

> **Os números de linha abaixo referem-se ao estado dos arquivos ANTES desta rodada de edições.**
> Os capítulos 1, 2 e 3 e o resumo foram reescritos, então as linhas mudaram. Use o trecho marcado
> como âncora de busca, ou `git diff` para ver o resultado.

Mudanças estruturais feitas nesta rodada, além das correções item a item:

- **Título** trocado para `Gateway Matter para dispositivos legados: integração de rádios em 433 MHz
  com código fixo e código rolante`.
- **Resumo** condensado de três parágrafos para um só, e o *abstract* acompanhou.
- **Seção da faixa ISM movida para antes da seção de modulação**, logo após a classificação das
  faixas, como ele pediu. A numeração passou a ser 2.2 ISM e 2.3 Modulação.
- **Subseções de Mercado Internacional e Mercado Brasileiro removidas**, substituídas por uma frase
  que preserva o argumento da base instalada sem a lista de marcas e de links de loja.
- **Os 14 blocos `itemize` viraram texto corrido**; sobraram dois `enumerate`, nas etapas do método
  e nas funções do aplicativo.
- **Títulos de seção passaram para caixa baixa** e o `A` solto em "O Espectro de Frequência A" saiu.
- **Referências novas** em `referencias.bib`: `Maxwell1865`, `Sadiku2018`, `Ulaby2015`,
  `AnatelPDFF2025` e `LoRaAlliance2020`.
- **Nota de rodapé** explicando FHSS.

Uma pendência que não veio das anotações: `capitulos/capitulo3.tex` usa **ESP32**, mas o PDF revisado
dizia **ESP32-S3**. O texto foi mantido como ESP32, que é o que aparece no resumo e no capítulo 1.
Confirme qual é a correta.

## ⚠️ Antes de começar

1. **Divergência entre o PDF revisado e o `.tex` atual:** `capitulos/capitulo3.tex:17` hoje diz `\textbf{ESP32} da Espressif`, mas o PDF revisado dizia **ESP32-S3**. Decida qual é a versão correta — foi a única divergência de conteúdo encontrada; o restante do texto confere.
2. **`capitulos/capitulo4.tex` (Conclusão) não está incluído** no build (`monografia.tex:117` está comentado) e contém apenas um lembrete. Nenhuma anotação caiu nele.
3. As **11 marcações sem comentário** eram todas sobre a grafia `SERôDIO` nas citações — consolidadas em um único item em `referencias.bib`.

## 🔁 Correções recorrentes (vale fazer em lote)

| Categoria | Itens |
|---|---|
| redação/estilo | 31 |
| caixa alta/baixa | 24 |
| italico/tradução | 24 |
| substituição literal | 16 |
| estrutura | 14 |
| conteúdo técnico | 13 |
| número/unidade | 13 |
| gramática | 10 |
| aspas | 10 |
| referências | 6 |
| pontuação | 2 |
| outros | 2 |
| bibliografia | 1 |
| compilação | 1 |

**Regras globais que o orientador repetiu** — aplique com busca no projeto inteiro:

- **Estrangeirismos:** traduzir ou pôr em itálico; e **inverter a ordem** — português primeiro, inglês entre parênteses. Uma vez apresentada a tradução, não repetir o termo em inglês. (Exceção citada por ele: palavras já aportuguesadas, como *software*/*hardware*, vão **sem** itálico — ver <https://www12.senado.leg.br/manualdecomunicacao/verbetes-acessorio/estrangeirismos-grafados-sem-italico-ou-aspas>.)
- **Decimal com vírgula:** `2.4 GHz` → `2,4 GHz`; `433.2 MHz` → `433,2 MHz`; `9.6 kbps` → `9,6 kbps`.
- **Espaço entre numeral e unidade:** `10mA` → `10 mA`; `433MHz` → `433 MHz`; `25kHz` → `25 kHz`.
- **Aspas:** remover; usar itálico, parênteses ou nota de rodapé no lugar.
- **Caixa:** nomes comuns e termos técnicos em minúscula (ex.: `Fixed Code` → `código fixo`, `Gateway` → `gateway`, títulos de subseção em caixa baixa).
- **Demonstrativos:** `Este/Esta` referindo-se a algo já mencionado → `Esse/Essa`.
- **Regência:** `visa mitigar` → `visa a mitigar`; `visa resolver` → `visa a resolver`.
- **Listas de tópicos** (`itemize`) devem virar texto corrido ou lista enumerada.
- **`robusto`** → `eficaz` / `efetiva` (3 ocorrências).
- **Pessoa do discurso:** eliminar 1ª pessoa (`nosso`); padronizar em 3ª pessoa.
- **Evitar:** `etc.`, travessões no lugar de vírgula, exageros (`imensa`, `perfeitas`, `vasta`), tom informal.

## 📋 Itens por arquivo

### `pretextuais/capa.tex` — 3 item(ns)

- [x] **L14** · p.1 · Text
      **estrutura** — Sugiro modificar o título da monografia. Ao invés de um título extenso, é mais razoável utilizar um título curto seguido de um subtítulo.
      `\titulo{Desenvolvimento de um Gateway de Integração para Dispositivos RF Legados (Fixed Code e Rolling Code) v…`

- [x] **L36** · p.2 · Highlight · `Projeto`
      **substituição literal** — "Proposta de projeto".

- [x] **L36** · p.2 · Highlight · `campu`
      **caixa alta/baixa** — Letra inicial maiúscula.


### `pretextuais/pretextuais.tex` — 10 item(ns)

- [x] **L120** · p.3 · Highlight · `de borda`
      **italico/tradução** — Não gosto dessa tradução para "edge devices".

- [x] **L120** · p.3 · Text
      **estrutura** — O resumo ficou muito longo. Além disso, não é usual dividi-lo em diferentes parágrafos, mas concentrá-lo em um só.
      `A automação residencial tem evoluído rapidamente, exigindo interoperabilidade, segurança e usabilidade para in…`

- [x] **L122** · p.3 · StrikeOut · `(fixed code`
      **italico/tradução** — Traduzir (precisaria fazer isso pouco acima também) ou usar itálico.

- [x] **L122** · p.3 · StrikeOut · `rolling code`
      **italico/tradução** — Traduzir (precisaria fazer isso pouco acima também) ou usar itálico.

- [x] **L123** · p.3 · StrikeOut · `endpoint`
      **italico/tradução** — Traduzir (precisaria fazer isso pouco acima também) ou usar itálico.

- [x] **L123** · p.3 · StrikeOut · `apps`
      **redação/estilo** — Muito informal.

- [x] **L125** · p.3 · StrikeOut · `fixed/rolling code`
      **italico/tradução** — Traduzir (precisaria fazer isso pouco acima também) ou usar itálico.

- [x] **L125** · p.3 · Highlight · `método`
      **redação/estilo** — Metodologia ou método?

- [x] **L125** · p.3 · Highlight · `Pesquisa & Desenvolvimento (P&D)`
      **redação/estilo** — Expressão normalmente associada ao contexto empresarial.

- [x] **L131** · p.3 · Highlight · `Matter`
      **redação/estilo** — Protocolo Matter.


### `capitulos/capitulo1.tex` — 15 item(ns)

- [x] **L3** · p.7 · Text
      **conteúdo técnico** — Vale a pena citar a arquitetura LoRaWAN.
      `A automação residencial tem se expandido rapidamente nas últimas décadas, impulsionada pela popularização da I…`

- [x] **L5** · p.7 · Text
      **italico/tradução** — Sugiro que se inverta a ordem: colocar a expressão em português e, entre parênteses, o termo em inglês. Inclusive, se a tradução não for cansagrada, então é recomendável favorecê-la em detrimento da versão em inglês. Essa é uma recomendação geral.
      `Dispositivos que operam em 433 MHz geralmente utilizam protocolos simples baseados em modulação OOK/ASK, com f…`

- [x] **L5** · p.7 · StrikeOut · `fixed code`
      **italico/tradução** — Usar itálico.

- [x] **L5** · p.7 · StrikeOut · `rolling code`
      **italico/tradução** — Usar itálico.

- [x] **L5** · p.7 · Highlight · `Em sistemas fixed code`
      **redação/estilo** — Para evitar a repetição excessiva de palavras, você pode escrever algo assim: "No primeiro caso, o transmissor (...)".

- [x] **L8** · p.7 · Text
      **gramática** — A pronome possessivo "nosso" está associado à primeira pessoa (do plural). É necessário decidir se o texto estará na primeira ou na terceira pessoa e manter a coerência. Em textos técnico-científicos de engenharia, o mais comum é empregar a terceira pessoa do plural.
      `Em nosso cotidiano, temos uma faixa bem conhecida que também não é licenciada: 2.4 GHz. No entanto, temos muit…`

- [x] **L8** · p.7 · StrikeOut · `2.4`
      **número/unidade** — "2,4" (vírgula, e não ponto).

- [x] **L8** · p.7 · Highlight · `A literatura demonstra`
      **conteúdo técnico** — Não é apenas uma questão de que a "literatura demonstra". Isso ocorre por uma razão física, já que sinais em frequências menores sofrem menor perda de propagação ao longo do caminho. A constante de atenuação associada ao meio é proporcional à frequência da onda eletromagnética.

- [x] **L19** · p.8 · Text
      **estrutura** — Não acho adequado o uso de listas de tópicos em textos acadêmicos. Ao invés disso, é mais razoável escrever uma lista enumerada.
      `\item o tipo de dispositivo (ex.: portão, interruptor, tomada);`

- [x] **L24** · p.8 · Text
      **referências** — Não olhei a referência, mas essa afirmação me parece ser muito forte.
      `Essa abordagem oferece maior controle, reduz a complexidade na implementação e evita interpretações incorretas…`

- [x] **L28** · p.8 · Highlight · `—`
      **pontuação** — Usar vírgula no lugar do travessão.

- [x] **L28** · p.8 · Highlight · `acessibilidade tecnológica.`
      **redação/estilo** — Expressão muito vaga.

- [x] **L29** · p.8 · Highlight · `Pesquisa & Desenvolvimento (P&D)`
      **redação/estilo** — Expressão normalmente associada ao contexto empresarial.

- [x] **L32** · p.8 · Highlight · `construção`
      **conteúdo técnico** — Não confundir "montagem" com "construção".

- [x] **L39** · p.8 · StrikeOut · `sistemas 433 MHz`
      **substituição literal** — "sistemas em 433 MHz".


### `capitulos/capitulo2.tex` — 109 item(ns)

- [x] **L6** · p.9 · Highlight · `Necessidade de Ordem`
      **redação/estilo** — Não ficou bom. Sugiro outra expressão, como: "Contexto histórico e necessidade de regulamentação".

- [x] **L9** · p.9 · Text
      **referências** — Adicionar uma referência para o primeiro parágrafo, por exemplo:
      FEYNMAN, Richard P.; LEIGHTON, Robert P.; SANDS, Matthew. The Feynman Lectures on Physics, Volume II: Mainly Electromagnetism and Matter. 12.ed. Nova Iorque: Basic Books, 2010. isbn: 978-0-465-07998-8.
      HAYT JUNIOR, William H.; BUCK, John A. Engineering electromagnetics. 8. ed. Nova Iorque: McGraw-Hill, 2012. isbn:
      978-0-07-338066-7.
      IDA, Nathan. Engineering Electromagnetics. 3. ed. Suíça: Springer International Publishing, 2015. isbn: 978-052-178-988-2.
      LEE, Thomas H. The Design of CMOS Radio-Frequency Integraed Circuits. 2. ed. Nova Iorque: Cambridge University Press, 2003. isbn: 978-0521835398.
      MAXWELL, J. Clerk. “A Dynamical Theory of the Electromagnetic Field”. Em: Philosophical Transactions of the Royal Society of London 155 (1865), pp. 459–512. issn: 02610523. url:
      http://www.jstor.org/stable/108892 (acesso em 15/11/2025).
      SADIKU, Mathew N. O. Elements of Electromagnetics. 7.ed. Nova Iorque: Oxford University Press, 2018. isbn: 9780190698614.
      ULABY, Fawwaz. T.; RAVAIOLI, Umberto. Fundamentals of Applied Electromagnetics. 7.ed. Upper Saddle River: Pearson Education, 2015. isbn: 978-0-13-335681-6.
      `Após a descoberta física das ondas eletromagnéticas por Maxwell e Hertz, houve um grande desenvolvimento de te…`

- [x] **L9** · p.9 · StrikeOut · `recurso natural finito`
      **conteúdo técnico** — Em tese, o espectro é definido para qualquer frequência.

- [x] **L9** · p.9 · StrikeOut · `ruído`
      **conteúdo técnico** — A rigor, usamos o termo "interferência" no contexto mencionado, mas você pode comentar que há "interferência e ruído".

- [x] **L11** · p.9 · StrikeOut · `caos`
      **redação/estilo** — Muito informal.

- [x] **L11** · p.9 · Text
      **referências** — Inserir uma referência para o Plano de Atribuição, Destinação e Distribuição de Radiofrequências, elaborado pela ANATEL, por exemplo: https://www.gov.br/anatel/pt-br/regulado/radiofrequencia/atribuicao-destinacao-e-distribuicao-de-faixas.
      `Foi essa necessidade de evitar o caos de interferências que transformou o espectro de uma curiosidade científi…`

- [x] **L16** · p.9 · Highlight · `(International Telecommunication Union)`
      **outros** — O mais adequado é apresentar a definição em português e, entre parênteses, indicar a sigla.

- [x] **L20** · p.9 · Highlight · `Ela divide o mundo em três regiões administrativas`
      **conteúdo técnico** — Citar quais são essas três regiões.

- [x] **L21** · p.9 · Highlight · `ex:`
      **número/unidade** — É melhor escrever por extenso: "(...) quais propósistos, por exemplo, reservar uma (...)".

- [x] **L26** · p.9 · Highlight · `macro`
      **redação/estilo** — Trocar por "gerais".

- [x] **L30** · p.9 · Highlight · `"zoneamento" d`
      **redação/estilo** — Usar outra palavra.

- [x] **L32** · p.10 · Highlight · `o do 5G`
      **substituição literal** — "o do padrão de telefonia móvel celular de quinta geração, 5G".

- [x] **L39** · p.10 · Highlight · `bandas, onde`
      **substituição literal** — "(...) bandas. Cada uma delas tem (...)".

- [x] **L41** · p.10 · StrikeOut · `Devido`
      **caixa alta/baixa** — Letra inicial minúscula.

- [x] **L42** · p.10 · StrikeOut · `(Indus- … trial,Scientific,Medical)`
      **italico/tradução** — A tradução de ISM já foi dada antes.

- [x] **L42** · p.10 · StrikeOut · `Celular`
      **caixa alta/baixa** — Letra inicial minúscula.

- [x] **L42** · p.10 · StrikeOut · `Digital`
      **caixa alta/baixa** — Letra inicial minúscula.

- [x] **L43** · p.10 · StrikeOut · `Satélites`
      **caixa alta/baixa** — Letra inicial minúscula.

- [x] **L54** · p.10 · StrikeOut · `pura`
      **redação/estilo** — Fora do contexto usual.

- [ ] **L54** · p.10 · Text
      **estrutura** — Ao tratar de esquemas de modulação, é muito útil apresentar figuras para ilustrar os conceitos citados.
      > PENDENTE: as figuras precisam ser produzidas. Foi deixado um `% TODO` em `capitulos/capitulo2.tex`, logo antes da seção de modulação.
      `A modulação ASK (\textit{Amplitude Shift Keying}) altera a amplitude da onda portadora para representar os dad…`

- [x] **L59** · p.10 · Highlight · `No OOK`
      **substituição literal** — "Na modulação OOK".

- [x] **L61** · p.11 · StrikeOut · `batteryless`
      **italico/tradução** — A tradução do termo em itálico é o contrário do que foi mencionado antes, ou seja, "sem bateria".

- [x] **L64** · p.11 · StrikeOut · `10mA`
      **número/unidade** — Deve-se usar um espaço entre o numeral e a unidade de medida: "10 mA", "-10 dBm".

- [x] **L64** · p.11 · StrikeOut · `Energética`
      **caixa alta/baixa** — Letra inicial minúscula.

- [x] **L65** · p.11 · StrikeOut · `Prático:`
      **caixa alta/baixa** — Letra inicial minúscula.

- [x] **L65** · p.11 · StrikeOut · `requerem`
      **gramática** — "requer".

- [x] **L65** · p.11 · StrikeOut · `9.6`
      **número/unidade** — "9,6".

- [x] **L65** · p.11 · StrikeOut · `throughput`
      **italico/tradução** — Utilizar o termo em língua portuguesa.

- [x] **L68** · p.11 · Text
      **conteúdo técnico** — A existência de desvantagens em comum em virtualmente todas as áreas da engenharia. Quase todas as técnicas possuem algum tipo de problema.
      `Contudo, a literatura aponta limitações. A modulação OOK apresenta um desempenho inferior em termos de rejeiçã…`

- [x] **L68** · p.11 · StrikeOut · `visa mitigar`
      **gramática** — "visa a mitigar".

- [x] **L68** · p.11 · Highlight · `robusto`
      **redação/estilo** — O termo robusto está relativamente fora de contexto. É mais adequado usar outra expressão, como "eficaz" ou "efetiva", por exemplo.

- [x] **L74** · p.11 · Text
      **estrutura** — A subseção 2.3 deveria ser sido apresentada antes da seção 2.2, logo após comentar a classificação das faixas de frequência e os usos mais comuns no Brasil.
      `As faixas ISM (Industrial, Scientific and Medical) são porções do espectro de radiofrequência reservadas inter…`

- [x] **L74** · p.11 · StrikeOut · `radiofrequência`
      **caixa alta/baixa** — Letra inicial minúscula.

- [x] **L75** · p.11 · StrikeOut · `"livres" e`
      **aspas** — Pode retirar as aspas. Ao invés disso, a definição pode ser colocada entre parênteses ou em uma nota de rodapé.

- [x] **L75** · p.11 · StrikeOut · `perfeitas`
      **redação/estilo** — Perfeição não existe na prática.

- [x] **L75** · p.11 · StrikeOut · `"ruído" das`
      **aspas** — Pode deixar sem aspas.

- [x] **L75** · p.11 · StrikeOut · `dorsal" da`
      **aspas** — Pode deixar sem aspas. Além disso, tenha cuidado com a falta de espaço após fechar as aspas.

- [x] **L75** · p.11 · Highlight · `robustas`
      **redação/estilo** — O termo robusto está relativamente fora de contexto. É mais adequado usar outra expressão, como "eficaz" ou "efetiva", por exemplo.

- [x] **L84** · p.12 · StrikeOut · `2.4`
      **número/unidade** — "2,4".

- [x] **L86** · p.12 · Text
      **estrutura** — É útil inserir uma nota de rodapé para explicar a técnica de FHSS.
      `A banda de 915 MHz é praticamente exclusiva para o mercado norte-americano para equipamentos de controle remot…`

- [x] **L87** · p.12 · StrikeOut · `2.4`
      **número/unidade** — "2,4".

- [x] **L88** · p.12 · StrikeOut · `etc,`
      **redação/estilo** — O uso de "etc" é desaconselhável em textos acadêmicos.

- [x] **L89** · p.12 · Highlight · `Por isso, para este trabalho`
      **substituição literal** — "Portanto, neste trabalho, será (...)".

- [x] **L91** · p.12 · StrikeOut · `433MHz`
      **substituição literal** — "433 MHz".

- [x] **L94** · p.12 · Highlight · `bem`
      **substituição literal** — "bastante".

- [x] **L95** · p.12 · StrikeOut · `433.2MHz` _(×2)_
      **número/unidade** — "433,2 MHz".

- [x] **L95** · p.12 · StrikeOut · `25kHz`
      **substituição literal** — "25 kHz".

- [x] **L95** · p.12 · StrikeOut · `o próximo canal de 25kHz é 433.225MHz`
      **redação/estilo** — Sugiro reescrever a frase destacada.

- [x] **L96** · p.12 · StrikeOut · `Esta`
      **gramática** — "Essa".

- [x] **L100** · p.12 · Text
      **estrutura** — Parágrafo redundante, pois a sua informação central já foi dada anteriormente. Sugiro removê-lo.
      `A frequência de 433 MHz é uma das faixas mais populares dentro do espectro ISM, principalmente por ser bem reg…`

- [x] **L103** · p.12 · StrikeOut · `baixíssimo`
      **redação/estilo** — Exagero.

- [x] **L105** · p.12 · StrikeOut · `2.4`
      **número/unidade** — "2,4".

- [x] **L105** · p.12 · StrikeOut · `na física da onda`
      **substituição literal** — "nos fundamentos da física da propagação de ondas eletromagnéticas".

- [x] **L105** · p.13 · StrikeOut · `excelente`
      **redação/estilo** — Exagero.

- [x] **L107** · p.13 · StrikeOut · `pouquíssima`
      **redação/estilo** — Exagerado.

- [x] **L112** · p.13 · StrikeOut · `falso (ex: mostra`
      **substituição literal** — "(...) falso, por exemplo, mostra uma (...)".

- [x] **L114** · p.13 · StrikeOut · `faca de dois gumes`
      **redação/estilo** — Informal.

- [x] **L114** · p.13 · StrikeOut · `Fixed Codes`
      **italico/tradução** — Usar a tradução apenas, com letras iniciais minúsculas.

- [x] **L116** · p.13 · StrikeOut · `Sinais`
      **caixa alta/baixa** — Letra inicial minúscula.

- [x] **L117** · p.13 · StrikeOut · `A`
      **caixa alta/baixa** — Usar letra minúscula.

- [x] **L117** · p.13 · StrikeOut · `frequên- … cia(GHANEM,2022).`
      **pontuação** — Faltou um espaço antes de abrir parênteses.

- [x] **L117** · p.13 · Highlight · `robustas`
      **redação/estilo** — O termo robusto está relativamente fora de contexto. É mais adequado usar outra expressão, como "eficaz" ou "efetiva", por exemplo.

- [x] **L127** · p.13 · Highlight · `imensa`
      **redação/estilo** — Exagero.

- [x] **L132** · p.13 · Highlight · `RF 433 MHz`
      **substituição literal** — "RF em 433 MHz".

- [x] **L133** · p.13 · Highlight · `“wall switches” R`
      **italico/tradução** — Usar itálico ao invés de aspas.

- [x] **L135** · p.14 · Highlight · `PIR)`
      **conteúdo técnico** — Definir.

- [x] **L142** · p.14 · Text
      **estrutura** — Sugiro excluir a subseção 2.4.1.
      `Existem várias empresas estrangeiras de automação residencial com portfólio, utilizando rádio em torno de 433 …`

- [x] **L145** · p.14 · Highlight · `fortes`
      **redação/estilo** — Informal.

- [x] **L146** · p.14 · Highlight · `RF 433`
      **substituição literal** — "RF em 433 MHz".

- [x] **L156** · p.14 · StrikeOut · `etc.)`
      **redação/estilo** — Não usar.

- [x] **L156** · p.14 · StrikeOut · `. Dentre os principais`
      **substituição literal** — "(...) portões, entre os quais se destacam:".

- [x] **L156** · p.14 · Text
      **estrutura** — Sugiro excluir a subseção 2.4.2.
      `No mercado brasileiro, é comum encontrar produtos nos segmentos de segurança eletrônica, alarmes, sensores (fu…`

- [x] **L180** · p.15 · Highlight · `camada de aplicação`
      **conteúdo técnico** — Camada de aplicação ou de rede?

- [x] **L183** · p.16 · StrikeOut · `hubs`
      **italico/tradução** — Traduzir ou colocar em itálico.

- [x] **L183** · p.16 · Text
      **estrutura** — A apresentação de conceitos no formato de tópicos deve ser evitada.
      `\item \textbf{Wi-Fi:} Utilizado para dispositivos que exigem maior largura de banda (como câmeras de segurança…`

- [x] **L184** · p.16 · Highlight · `estabilidade`
      **redação/estilo** — Termo um pouco fora de contexto. Sugiro trocar por alguma palavra tecnicamente mais adequada.

- [x] **L184** · p.16 · StrikeOut · `(bridges`
      **redação/estilo** — Desnecessário.

- [x] **L185** · p.16 · StrikeOut · `mesh`
      **italico/tradução** — Traduzir.

- [x] **L188** · p.16 · StrikeOut · `Este`
      **gramática** — "Esse".

- [x] **L194** · p.16 · StrikeOut · `desta`
      **substituição literal** — "dessa".

- [x] **L194** · p.16 · StrikeOut · `frequência`
      **conteúdo técnico** — Não confundir rede com frequência.

- [x] **L194** · p.16 · StrikeOut · `Bridge`
      **italico/tradução** — Traduzir.

- [x] **L194** · p.16 · StrikeOut · `"nós em ponte"`
      **aspas** — Retirar as aspas.

- [x] **L200** · p.16 · Text
      **estrutura** — Precisa haver uma conexão mais clara e coesa entre os conceitos abordados anteriormente e a nova subseção.
      `A promessa da casa inteligente reside na capacidade de dispositivos operarem em harmonia para aumentar o confo…`

- [x] **L203** · p.17 · StrikeOut · `"jardins murados"`
      **aspas** — Retirar as aspas.

- [x] **L208** · p.17 · StrikeOut · `fixed`
      **italico/tradução** — Traduzir.

- [x] **L208** · p.17 · StrikeOut · `u rolling code`
      **aspas** — Corrigir as aspas.

- [x] **L210** · p.17 · StrikeOut · `(mesh`
      **italico/tradução** — Não precisa mais apresentar o termo em inglês quando já tiver explicitado a tradução anteriormente.

- [x] **L210** · p.17 · StrikeOut · `feedback`
      **italico/tradução** — Palavra grafada SEM itálico. Confira: https://www12.senado.leg.br/manualdecomunicacao/verbetes-acessorio/estrangeirismos-grafados-sem-italico-ou-aspas.

- [x] **L212** · p.17 · Text
      **estrutura** — Os dois tópicos aqui apareceram do nada, sem contextualização apropriada.
      `\item \textbf{Ausência de Confirmação:} O controlador envia o comando RF, mas não sabe se a ação foi executada…`

- [x] **L212** · p.17 · StrikeOut · `O`
      **caixa alta/baixa** — Letra minúscula.

- [x] **L213** · p.17 · StrikeOut · `S`
      **caixa alta/baixa** — Letra minúscula.

- [x] **L216** · p.17 · StrikeOut · `"cegueira"` _(×2)_
      **aspas** — Retirar as aspas.

- [x] **L216** · p.17 · StrikeOut · `Gateway`
      **caixa alta/baixa** — Letra inicial minúscula.

- [x] **L222** · p.18 · StrikeOut · `Esta`
      **gramática** — "Essa".

- [x] **L224** · p.18 · StrikeOut · `ex`
      **número/unidade** — Escrever por extenso.

- [x] **L224** · p.18 · StrikeOut · `(Bridges`
      **redação/estilo** — Excluir.

- [x] **L224** · p.18 · StrikeOut · `End Nodes`
      **redação/estilo** — Excluir.

- [x] **L226** · p.18 · StrikeOut · `Bridge`
      **italico/tradução** — Traduzir.

- [x] **L231** · p.18 · StrikeOut · `Gateway`
      **caixa alta/baixa** — Letra inicial minúscula.

- [x] **L231** · p.18 · StrikeOut · `Bridge`
      **italico/tradução** — Traduzir.

- [x] **L234** · p.18 · StrikeOut · `Gateway`
      **caixa alta/baixa** — Letra inicial minúscula.

- [x] **L237** · p.18 · StrikeOut · `visa resolver`
      **gramática** — "visa a resolver".

- [x] **L237** · p.18 · Highlight · `"inteligentes"`
      **aspas** — Remover as aspas.

- [x] **L239** · p.19 · StrikeOut · `E-lixo`
      **conteúdo técnico** — É necessário definir claramente as expressões que não tenham sido explicadas antes.

- [x] **L240** · p.19 · StrikeOut · `RF 433 MHz`
      **substituição literal** — "RF em 433 MHz".

- [x] **L240** · p.19 · StrikeOut · `Gateway`
      **caixa alta/baixa** — Letra inicial minúscula.

- [x] **L240** · p.19 · Text
      **conteúdo técnico** — É necessário refletir se esse tipo de aplicação realmente gera algum impacto para famílias de menor renda, que possuem necessidades mais urgentes.
      `\item \textbf{Democratização da Automação:} Dispositivos RF 433 MHz custam uma fração do preço de dispositivos…`

- [x] **L243** · p.19 · StrikeOut · `Gateway`
      **caixa alta/baixa** — Letra inicial minúscula.


### `capitulos/capitulo3.tex` — 25 item(ns)

- [x] **L6** · p.20 · StrikeOut · `Gateway de Integração`
      **caixa alta/baixa** — Letra inicial minúscula.

- [x] **L6** · p.20 · Highlight · `rádio frequência (RF)`
      **redação/estilo** — Só "RF".

- [x] **L9** · p.20 · StrikeOut · `CamadadeBorda … (DispositivosRF),aCamadadeIntermediação(oGatewayProposto)eaCamadadeAplicação … (Ecossistema`
      **caixa alta/baixa** — Letra inicial minúscula.

- [x] **L11** · p.20 · StrikeOut · `modulares`
      **gramática** — "modulados".

- [x] **L11** · p.20 · StrikeOut · `Ga- … teway`
      **caixa alta/baixa** — Letra inicial minúscula.

- [x] **L11** · p.20 · StrikeOut · `ex`
      **número/unidade** — Escrever por extenso.

- [x] **L17** · p.20 · Text
      **estrutura** — A apresentação de conceitos no formato de tópicos deve ser evitada.
      `\item \textbf{Microcontrolador (SoC):} Será utilizado o \textbf{ESP32} da Espressif. A escolha justifica-se pe…`

- [x] **L18** · p.20 · StrikeOut · `433.92`
      **número/unidade** — Usar vírgula, e não ponto.

- [x] **L22** · p.21 · StrikeOut · `esp- … matter`
      **redação/estilo** — Mudou o tipo de fonte. Sugiro padronização.

- [x] **L24** · p.21 · StrikeOut · `3.1.3.1`
      **estrutura** — Se inseriu dois pontos no parágrafo anterior, então não precisa iniciar uma nova subseção enumerada.

- [x] **L25** · p.21 · StrikeOut · `"escuta"`
      **aspas** — Remover as aspas.

- [x] **L25** · p.21 · StrikeOut · `do`
      **outros** — "do chip" ou "do transceptor".

- [x] **L27** · p.21 · StrikeOut · `ex`
      **número/unidade** — Escrever por extenso.

- [x] **L31** · p.21 · StrikeOut · `Bridge`
      **italico/tradução** — Traduzir.

- [x] **L32** · p.21 · StrikeOut · `"Endpoits Virtuais"`
      **italico/tradução** — Traduzir e remover as aspas.

- [x] **L32** · p.21 · StrikeOut · `ex` _(×2)_
      **número/unidade** — Escrever por extenso.

- [x] **L35** · p.21 · StrikeOut · `Gateway`
      **caixa alta/baixa** — Letra inicial minúscula.

- [x] **L35** · p.21 · StrikeOut · `Este`
      **gramática** — "Esse".

- [x] **L37** · p.21 · StrikeOut · `Gateway`
      **caixa alta/baixa** — Letra inicial minúscula.

- [x] **L37** · p.21 · StrikeOut · `"Modo de Aprendizagem"`
      **caixa alta/baixa** — Remover as aspas e usar letras iniciais minúsculas.

- [x] **L38** · p.21 · StrikeOut · `Lâmpada, Tomada, Sensor, Portão`
      **caixa alta/baixa** — Letras iniciais minúsculas.

- [x] **L39** · p.21 · StrikeOut · `”OsinalRFhexadecimal0xA1B2correspondeaoEndpo- … intMatter2”.`
      **aspas** — Remover as aspas e explicar melhor.

- [x] **L41** · p.21 · StrikeOut · `Esta`
      **gramática** — "Essa".

- [x] **L47** · p.22 · StrikeOut · `Hub`
      **italico/tradução** — Itálico e letra inicial minúscula.

- [x] **L50** · p.22 · Highlight · `estabilidade`
      **conteúdo técnico** — Não é o termo mais adequado no contexto em questão, já que você quer medir a confiabilidade da comunicação.


### `referencias.bib` — 4 item(ns)

- [ ] **?** · p.23 · Text · `(arquivo inteiro)`
      **referências** — Recomendo que verifique a grafia dos nomes de alguns autores e de certos trabalhos.
      > PARCIAL: corrigido `Ser{\^o}dio` e `Ant{\'o}nio` em `referencias.bib`. A conferência dos demais títulos e nomes depende de você.

- [ ] **L25** · p.24 · StrikeOut · `@misc{Tele-radio2020}`
      **referências** — Existem referências melhores.
      > PENDENTE: exige buscar substitutos. A referência foi mantida.

- [ ] **L67** · p.24 · StrikeOut · `@misc{Teleco2022}`
      **referências** — Existem referências melhores.
      > PENDENTE: exige buscar substitutos. A referência foi mantida.

- [x] **L152** · p.15 · StrikeOut · `Carlos Serôdio` _(×11)_
      **bibliografia** — Grafia do sobrenome quebra na citação: sai "SERôDIO" em vez de "SERÔDIO".


### `monografia.tex` — 1 item(ns)

- [ ] **L128** · p.22 · StrikeOut · `abntex2-optionsreferencias`
      **compilação** — Texto "abntex2-options referencias" impresso ao fim da p.22 — artefato de compilação do \bibliography (.bbl). Corrigir o build.
      > PENDENTE: nenhuma alteração de código. O repositório já tem `fix-bibtex.sh` para esse problema; o PDF revisado foi gerado sem rodar a receita completa.

