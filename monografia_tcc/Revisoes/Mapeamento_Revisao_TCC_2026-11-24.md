# Mapeamento de revisão da monografia — versão atual de 24/11/2026

**Autor do trabalho:** Luan de Barros Conceição.  
**Documento de referência:** PDF anexado `monografia.pdf`, 30 páginas físicas, identificado como versão atual para esta revisão.  
**Natureza desta entrega:** parecer de coerência, mapa de alterações e propostas de substituição. O PDF original foi preservado; este arquivo não é uma monografia integralmente revisada. Esta atualização incorpora os resultados agregados informados pelo autor: 50 tentativas bem-sucedidas em cada uma das distâncias de 1, 3 e 5 m, além da observação de pressões repetidas do mesmo botão.

## 1. Controle da versão e regra de evidência

A versão de referência é exclusivamente o PDF anexado em 24/11/2026, com 174.057 bytes e SHA-256 `2a30c6cbd974f599de19d880b4805a55fac8b0368b25d99e2a6bc923acd1d490`. Identificador persistente: `libfile_e980dd915a0081919ed1d971716918d6`. Ele substitui, como base textual desta revisão, os PDFs anteriores da monografia.

O relatório utiliza **páginas físicas do PDF**, contadas desde a capa. Quando necessário, informa também a página impressa. Exemplo: página física 22 = página impressa 21. Os números mudarão após a edição; os títulos e as âncoras textuais são os localizadores duráveis.

As propostas abaixo são apresentadas seção por seção. Elas devem ser incorporadas ao fonte LaTeX e recompiladas, preservando o original para comparação. Os comandos `\cite{...}` somente poderão ser definidos depois de conferir as chaves do arquivo `.bib`, que não foi anexado.

**Atualização desta revisão:** incorporados os Pontos 1 e 2 solicitados pelo autor em 24/11/2026. As contagens são dados de ensaio declarados pelo autor; os percentuais e o total consolidado são cálculos a partir dessas contagens. Não foram fornecidos novos registros individuais, tempos de resposta ou condições completas de cada tentativa.

### 1.1 Escopo adotado

Protótipo de recepção de comandos de um controle comercializado como EV1527, na região de 433 MHz, com CC1101 e ESP32. O firmware reconhece códigos cadastrados e solicita On/Off a um segundo ESP32 que executa o servidor correspondente no Matter e aciona um LED. O gateway opera como cliente OnOff, com comissionamento, binding e permissões configurados para o ensaio. O cadastro associa dois códigos às funções predefinidas A→On e B→Off.

Não fazem parte da implementação funcional demonstrada: retransmissão RF acionada por Matter, ponte Matter formal com endpoints bridged dinâmicos, cadastro de múltiplas classes de dispositivos, aplicativo móvel, inferência automática de protocolo ou integração já demonstrada com assistentes comerciais.

### 1.2 O que pode ser apresentado em cada nível

| Nível de evidência | Conteúdo disponível | Uso permitido no texto |
|---|---|---|
| Implementação entregue | Adaptador RF nativo, decodificador restrito, cadastro em NVS, alvo com LED e configurador USB | Descrever arquitetura e algoritmos; indicar versões e arquivos. |
| Registros apresentados nesta conversa | `PRESS` para A/B, solicitações Matter, respostas `Status=0x0`, relatos de acendimento e apagamento | Sustentar demonstração funcional, preservando logs e observações como evidências do ensaio. |
| Validação relatada pelo operador | Clear desabilitou os códigos; recadastro restaurou a operação; testes de reinicialização foram informados | Redigir como observação do ensaio somente com registro do procedimento, data e condições; não converter o relato em estatística. |
| Resultados agregados informados pelo autor em 24/11/2026 | 50/50 tentativas em 1 m, 50/50 em 3 m e 50/50 em 5 m; manutenção do estado nas pressões sucessivas do mesmo botão | Apresentar taxa observada de sucesso funcional por distância, sem equiparar a perda de pacotes, latência ou garantia de operação universal. |
| Configurador gráfico | Código fornecido e testes automatizados descritos | Apresentar como interface implementada; falta confirmação inequívoca do ensaio físico pela GUI para chamá-la de validada em bancada. |
| Instrumentação de métricas | Pacote entregue; instalação encontrou incompatibilidade na verificação do CMake, para a qual foi sugerido ajuste | Manter como extensão em desenvolvimento. Não há confirmação de build, execução na placa ou resultados de desempenho dessa versão. |
| Caracterização espectral do PPA | Texto do PDF menciona observação de 433,968 MHz, sem todos os parâmetros instrumentais | Preservar, se necessário, como exploração histórica de outra unidade. Não usar para caracterizar o EV1527 atual. |

## 2. Diagnóstico principal

O PDF ainda descreve outra arquitetura: RF bidirecional e representação de equipamentos por uma Matter Bridge. O programa funcional traduz uma entrada RF em uma solicitação cliente-servidor Matter. A revisão precisa mudar o **modelo de operação**, e não apenas trocar a palavra “ponte” por “gateway”.

O exemplo oficial `light_switch` é referência direta para o cliente OnOff, binding e configuração de acesso [T4]. Os artigos sobre interoperabilidade contextualizam a pesquisa; não comprovam a implementação particular do gateway. Resultados do protótipo dependem dos próprios ensaios.

## 3. Mapa de alterações em todo o documento

A tabela abaixo identifica onde intervir e qual será a função de cada mudança. Sua autoria é desta revisão, com base no PDF e nos fontes consultados.

| Local atual — página física | Âncora ou conteúdo | Ação necessária | Destino/conteúdo proposto |
|---|---|---|---|
| Capa e folha de rosto — 1–2 | “Integração de Dispositivos Residenciais Legados” | Delimitar o título; manter autor/instituição/orientação | Gateway RF–Matter para acionamento por controle de código fixo; proposta em 4.1. |
| Resumo — 3 | “receber e transmitir”; ensaios RF→Matter e Matter→RF | Substituir integralmente | Recepção RF, tradução em On/Off, cadastro local e validação funcional; 4.2. |
| Abstract — 4 | “receive and transmit”; “both directions” | Atualizar em correspondência com o resumo | Texto em 4.3. |
| Sumário — 5–6 | Bridge, Matter–RF e ausência de desenvolvimento/conclusão | Regenerar após reestruturação | Estrutura proposta em 6. |
| Introdução — 7–8 | Captura/armazenamento/retransmissão; representação pela ponte | Preservar contexto e substituir a apresentação da solução | Textos em 4.4; sem generalizar para todos os dispositivos em 433 MHz. |
| Justificativa — 8–9 | “comunicação nas duas direções” | Retirar bidirecionalidade como contribuição realizada | Reaproveitamento de controle legado como entrada para alvo Matter; 4.5. |
| Problema — 9 | Integração ampla por gateway configurável | Tornar verificável na bancada atual | Pergunta em 4.6. |
| Objetivos — 9 | Quatro objetivos com transmissão, bridge e métricas | Substituir; esta versão difere da lista mais antiga da conversa | Objetivos em 4.7. |
| 2.1–2.1.1 — 10 | Contexto regulatório e Ato 14.448 | Manter contexto; conferir referências e ano do ato | Não afirmar certificação/conformidade experimental do protótipo. |
| 2.2 — 10–11 | Aplicações RF e equações de Shannon/Friis com “??” | Manter contexto; remover equações se não forem aplicadas | Não apresentar cálculo teórico de alcance sem parâmetros medidos; 5.1. |
| 2.3–2.3.1 — 11–12 | ASK/OOK e retransmissão como necessidade | Trocar finalidade para recepção e interpretação temporal | Complementar com CC1101 e DN022 [T1–T2]. |
| 2.4.1 — 13 | “No fluxo inverso...” | Retirar promessa do mesmo protótipo bidirecional | Reconhecimento do padrão lógico; 5.2. |
| 2.4.2–2.4.3 — 13–14 | Segurança e rolling code | Preservar como contextualização e limite | Não prometer implementação de rolling code; fonte existente [E3]. |
| 2.5 — 14–15 | “recebe e transmite” como descrição do gateway | Delimitar papel de tradutor de comandos | Reaproveitar contexto de heterogeneidade [E1–E2]. |
| 2.6–2.6.2 — 15–16 | Modelo de dados e conectividade | Manter, corrigir citações e acrescentar configuração e operação Matter | Distinguir comando, atributo, resposta e estado físico; acrescentar subseção detalhada conforme 5.5. |
| 2.6.3 — 16 | “correspondência direta” da Matter Bridge com este trabalho | Substituir título e retirar equivalência | “Gateway de comandos e distinção em relação à Matter Bridge”; 5.3. |
| 2.7 — 16–17 | Plataforma e exemplos de ponte | Usar exemplo realmente aproveitado | Introduzir `light_switch`, cliente OnOff e versão fixada [T4]. |
| Abertura da metodologia/Figura 1 — 18 | “Integrar aplicativo e ponte”; “Ensaiar os dois fluxos” | Redesenhar sequência | Etapas reais de integração e validação; 4.8 e 7. |
| 3.1/Tabela 1 — 18–19 | RX/TX como requisito; “expor funções à rede” | Reescrever requisitos | Receber RF e solicitar ações ao alvo Matter; tabela em 4.9. |
| 3.2.1 — 19–20 | Microcontrolador “previsto”; citações ausentes | Identificar montagem efetiva | Placa com ESP32-WROOM-32; acrescentar fonte primária [T3]. |
| 3.2.2 — 20–21 | TX obrigatório para justificar CC1101 | Separar capacidade do componente e recurso usado | O rádio tem TX, mas este fluxo utiliza RX; 4.10. |
| 3.3 — 21 | Dispositivo ainda será escolhido; analisador obrigatório | Substituir integralmente | EV1527 selecionado, captura digital, alvo com LED e procedimento funcional; 4.11. |
| 3.4/Figura 2 — 22 | Ponte com setas RF nos dois sentidos | Substituir arquitetura | Controle→CC1101→gateway cliente→alvo servidor→LED; 4.12 e 7. |
| 3.4.1 — 22–23 | Independência de família e representação genérica | Corrigir abrangência | Parser restrito a 24 bits e formato compatível com perfil observado; 4.13. |
| 3.4.2 — 23–24 | Cadastro de equipamentos/classes/endpoints | Substituir pelo cadastro A/B real | NVS, funções fixas, console e GUI separada; 4.14. |
| 3.4.3 — 24 | Representação por Matter Bridge | Substituir integralmente | “Integração Matter: cliente, alvo, binding e ACL”; 4.15. |
| 3.4.4/Figura 3 — 24–25 | Atualizar atributo/evento da ponte | Reescrever fluxo | Enviar Invoke On/Off ao servidor remoto; 4.16 e 7. |
| 3.4.5/Figura 4 — 25–26 | Matter→RF e bidirecionalidade | Retirar da arquitetura executada | Migrar para trabalhos futuros ou substituir por procedimento de isolamento; 4.17. |
| 3.4.6 — 26 | Estado inferido de atuador RF representado | Substituir | “Solicitação, confirmação e atuação física”; 4.18. |
| 3.4.7 — 27 | Segurança da ponte bidirecional | Manter limite do RF, ajustar sujeito e escopo | Texto em 4.19. |
| Capítulo 4/4.1 — 28 | Único resultado: medição PPA | Reorganizar e acrescentar resultados do protótipo atual | Separar unidades, captura EV1527, 50/50 tentativas por distância e observação A/A–B/B; 4.20. |
| Conclusão — ausente | Não há capítulo de conclusão no sumário atual | Acrescentar após organizar evidências | Síntese delimitada e trabalhos futuros; 4.21. |
| Referências — 29–30 | Faltam documentação/fonte dos programas; títulos importados | Completar e normalizar | Auditoria e lista em 8. |
| Formatação transversal | “??”, “abntex2-optionsreferencias”, numeração 1.0.x | Corrigir no LaTeX | Lista de verificações em 9. |

## 4. Conteúdos sugeridos para substituição

Os blocos abaixo são propostas de redação. As indicações editoriais e códigos de referência [E...] e [T...] não devem permanecer literalmente na monografia: substitua-os por citações do `.bib`. Informações de montagem e software são descrições do protótipo e decisões de projeto, não conclusões atribuídas a artigos.

### 4.1 Título — capa e folha de rosto

**Proposta preferencial:**

> Desenvolvimento e validação funcional de um gateway RF–Matter para acionamento de dispositivos por controle de código fixo em 433 MHz

O título atual também pode ser mantido se a delimitação for explícita no resumo e nos objetivos. A proposta acima reduz a expectativa de uma ponte genérica para múltiplas classes de equipamentos. Atualizar metadados do PDF, folha de aprovação e demais ocorrências do título ao editar o fonte.

### 4.2 Resumo — página física 3

> Este trabalho apresenta o desenvolvimento de um protótipo de gateway para utilizar comandos de um controle remoto de código fixo na região de 433 MHz no acionamento de um dispositivo Matter em rede local. A solução emprega um ESP32 associado ao transceptor CC1101 para receber sinais de radiofrequência e reconhecer códigos previamente cadastrados. Esses códigos são associados às funções de ligar e desligar e traduzidos em comandos do cluster OnOff por meio da pilha esp-matter. O dispositivo de destino é um segundo ESP32, configurado como servidor Matter, com uma saída conectada a um LED. A configuração local permite cadastrar e excluir os códigos, mantendo-os em armazenamento não volátil. O desenvolvimento foi organizado em etapas de comunicação SPI, recepção RF, comunicação Matter isolada, configuração de vínculos e integração dos subsistemas. A validação funcional considera o reconhecimento dos comandos, a resposta do alvo, a atuação observada no LED e o comportamento do cadastro após reinicialização. Nos ensaios informados pelo autor, as 50 tentativas realizadas em cada distância de 1, 3 e 5 m foram bem-sucedidas segundo o critério funcional observado. Pressões sucessivas do mesmo botão mantiveram o estado comandado. O protótipo foi delimitado ao fluxo RF–Matter.

**Palavras-chave sugeridas:** Matter; automação residencial; radiofrequência; código fixo; gateway.

Nota editorial: as contagens acrescentadas ao resumo devem corresponder à tabela do item 4.20. Elas não provêm da instrumentação de latência ainda pendente. Não acrescentar tempos, distribuição entre A/B ou condições de visada não informadas.

### 4.3 Abstract — página física 4

> This work presents the development of a gateway prototype that uses commands from a fixed-code remote control operating in the 433 MHz region to actuate a Matter device on a local network. The solution combines an ESP32 and a CC1101 transceiver to receive radio-frequency signals and recognize previously registered codes. These codes are assigned to predefined on and off functions and translated into OnOff cluster commands using the esp-matter stack. The target device is a second ESP32 configured as a Matter server with an LED-connected output. Local configuration supports code registration and removal, with persistent storage. Development followed incremental stages covering SPI communication, RF reception, isolated Matter communication, binding configuration, and subsystem integration. Functional validation considers command recognition, target responses, observed LED actuation, and registration behavior after gateway restart. In the trials reported by the author, all 50 attempts at each distance of 1, 3, and 5 m met the observed functional criterion. Successive presses of the same button preserved the commanded state. The prototype was limited to the RF-to-Matter direction.

**Keywords:** Matter; home automation; radio frequency; fixed code; gateway.

### 4.4 Apresentação da solução na introdução — páginas físicas 7–8

Substituir os trechos que apresentam a retransmissão e a ponte como funções deste protótipo:

> Neste trabalho, a investigação concentra-se no uso de um controle remoto de código fixo como entrada para o acionamento de um dispositivo Matter. O gateway recebe o sinal por meio do CC1101, reconhece o código cadastrado e solicita a função correspondente ao alvo na rede local. Essa delimitação permite estudar a tradução de comandos entre a interface RF legada e uma aplicação Matter sem modificar o controle remoto.
>
> A implementação utiliza uma placa com ESP32-WROOM-32 e um módulo CC1101. No domínio Matter, o gateway desempenha a função de cliente OnOff, enquanto um segundo ESP32 executa o servidor correspondente e aciona um LED. O cadastro local associa dois códigos às funções predefinidas de ligar e desligar. A configuração de confiança e de destino é realizada por comissionamento, permissões de acesso e binding. A aplicação deriva do exemplo oficial light_switch do esp-matter [T4].

Manter os parágrafos iniciais de contextualização com [E1] e [E2], sem apresentá-los como demonstração do hardware construído.

### 4.5 Justificativa — páginas físicas 8–9

> A proposta investiga o reaproveitamento de um controle de radiofrequência de código fixo como interface de acionamento de um alvo Matter. O interesse reside na possibilidade de utilizar uma entrada legada em uma aplicação de automação com comunicação padronizada, por meio de um elemento intermediário configurável. No recorte adotado, a validação funcional permite verificar a associação entre os códigos cadastrados e os comandos executados no alvo, além da persistência do cadastro. A investigação não pressupõe compatibilidade com todos os controles de 433 MHz nem a implementação do caminho inverso de transmissão RF.

Preservar a delimitação de código fixo e a discussão sobre replay. A referência [E3] contextualiza segurança de controles; não prova a execução ou a proteção do protótipo.

### 4.6 Problema de pesquisa — página física 9

> Como receber e reconhecer comandos de um controle remoto de código fixo na região de 433 MHz e traduzi-los, por meio de um gateway com cadastro persistente, em ações de ligar e desligar um dispositivo Matter na rede local?

### 4.7 Objetivos — página física 9

**Objetivo geral**

> Desenvolver e validar funcionalmente um protótipo de gateway baseado em ESP32 e CC1101, capaz de receber comandos de um controle remoto de código fixo na faixa de 433 MHz e traduzi-los em comandos Matter para o acionamento de um dispositivo na rede local.

**Objetivos específicos**

1. Caracterizar os códigos e as temporizações dos sinais do controle remoto selecionado para os ensaios.
2. Implementar a montagem do gateway, integrando o ESP32 ao CC1101 para recepção e processamento dos sinais RF.
3. Desenvolver rotinas de decodificação e reconhecimento dos códigos cadastrados, com tratamento das repetições transmitidas pelo controle.
4. Implementar o cadastro, o armazenamento persistente e a exclusão de códigos por meio de uma interface local de configuração, associados às funções predefinidas de ligar e desligar.
5. Implementar o envio de comandos OnOff a um alvo Matter previamente comissionado e vinculado ao gateway, utilizando a pilha esp-matter.
6. Validar o fluxo RF–Matter por meio da atuação observada em um alvo com LED e verificar a manutenção do cadastro após reinicialização.

O objetivo de interface é atendido pelo cadastro local, não implica aplicativo móvel ou alteração livre de classes de dispositivos. O objetivo de caracterização não promete medição instrumental da frequência de portadora. As contagens agora informadas permitem apresentar uma taxa observada de sucesso funcional por distância. A medição de latência e as métricas produzidas pela instrumentação adicional permanecem pendentes e não são reivindicadas neste objetivo.

### 4.8 Abertura da metodologia — página física 18

> O desenvolvimento foi organizado em etapas incrementais para permitir a verificação isolada dos subsistemas. Inicialmente, foram definidos os componentes e as conexões entre o ESP32 e o CC1101. Em seguida, a comunicação SPI e a recepção dos códigos do controle foram verificadas. No domínio Matter, o alvo foi comissionado e comandado independentemente da entrada RF. Após a configuração de binding e das permissões de acesso, os comandos do gateway foram testados por console. Por fim, o reconhecimento RF foi integrado ao envio de comandos para o alvo.
>
> A validação funcional distingue três observações: reconhecimento de uma pressão válida pelo gateway; resultado da interação Matter; e mudança física observada no LED do alvo. Também são verificados os procedimentos de cadastro, exclusão e recuperação do cadastro após reinicialização. Esse procedimento não mede, por si só, a latência física ponta a ponta ou a perda de pacotes RF.

A expressão “foram verificados” deverá acompanhar registros do ensaio. Caso algum procedimento ainda não tenha registro, utilizar “o procedimento prevê verificar” no trecho correspondente.

**Complemento metodológico a inserir após os parágrafos anteriores:**

> A verificação funcional foi organizada em três condições de distância entre o controle remoto e o gateway: 1, 3 e 5 m. Em cada condição foram realizadas 50 tentativas, sendo o resultado classificado conforme a correspondência observada entre a função solicitada e o estado do LED. A taxa observada de sucesso funcional foi calculada pela razão entre tentativas consideradas bem-sucedidas e o total de tentativas da condição. As pressões sucessivas de um mesmo botão foram analisadas como uma verificação adicional de manutenção do estado comandado.

Nota editorial: o autor informou os totais, mas não detalhou a distribuição A/B, a duração das pressões, as pausas, a orientação, os obstáculos nem se as repetições A/A e B/B integraram as 50 tentativas. Não preencher esses campos por suposição. Se as repetições integrarem a contagem, manter essa distinção ao interpretar a taxa: um LED que já está no estado desejado pode permanecer assim mesmo se uma nova transmissão não for recebida.

### 4.9 Requisitos e Tabela 1 — páginas físicas 18–19

Substituir a descrição de bidirecionalidade pelo seguinte quadro de requisitos. A tabela proposta relaciona as funções realmente utilizadas aos respectivos suportes técnicos; fonte: elaboração do autor a partir de [T1–T5, T8].

| Requisito | Aplicação no protótipo | Suporte documental |
|---|---|---|
| Conectividade IP | Comunicação Matter do gateway com o alvo | ESP32 e esp-matter [T3–T4] |
| SPI | Configuração e consulta do rádio | Driver SPI ESP-IDF [T8] e CC1101 [T1] |
| Recepção RF em 433 MHz | Receber o controle selecionado | CC1101 [T1] |
| ASK/OOK e dados demodulados | Entregar sinal para interpretação temporal | CC1101 e DN022 [T1–T2] |
| Entrada digital e temporização | Capturar transições para decodificação | GPIO ESP-IDF [T8] e firmware autoral |
| Persistência | Manter códigos A/B entre reinicializações | NVS [T5] |
| Cadastro local | Cadastrar e desabilitar códigos sem recompilar | Console autoral; configurador USB como interface adicional |
| Alvo observável | Relacionar comandos a uma saída física | Segundo ESP32 com LED; montagem e ensaio do autor |

### 4.10 Componentes — páginas físicas 19–21

**Para 3.2.1, substituir a descrição de microcontrolador apenas “previsto”:**

> O protótipo utiliza uma placa de desenvolvimento com módulo ESP32-WROOM-32. O módulo reúne processamento, Wi-Fi, SPI e GPIOs, recursos empregados na configuração do rádio, no tratamento dos sinais demodulados e na comunicação com o alvo Matter. As características elétricas e de interfaces são especificações do fabricante, e não resultados medidos neste trabalho [T3].

**Para a abertura de 3.2.2:**

> O CC1101 foi selecionado por permitir configuração da recepção na região de frequência do controle utilizado e disponibilizar uma interface digital para tratamento do sinal demodulado. Embora seja um transceptor, a função operacional utilizada no fluxo integrado deste trabalho é a recepção. A capacidade de transmissão permanece como possibilidade de extensão e não é apresentada como resultado do protótipo.

Conservar a descrição técnica do componente com [T1], mas reduzir a discussão de TX ao contexto de capacidade. Não acrescentar leituras de RSSI, LQI ou sensibilidade aos resultados sem registros desses ensaios. A DN022 [T2] orienta ajustes OOK/ASK; não demonstra que a configuração escolhida seja ótima.

### 4.11 Seleção do dispositivo e procedimento — página física 21

> Foi selecionado um controle remoto comercializado como EV1527, com dois botões, para os ensaios de recepção e acionamento. Na etapa inicial, o programa de diagnóstico registrou o valor recebido, o comprimento da mensagem, a classificação do formato de pulsos e o tempo-base estimado. As amostras apresentadas indicaram códigos distintos para A e B e mensagens de 24 bits. A indicação de protocolo 1 da biblioteca rc-switch foi utilizada como descrição do formato reconhecido, e não como identificação inequívoca do circuito integrado do controle [T6].
>
> A caracterização utilizada na integração é digital e temporal. A configuração de sintonia do CC1101 é documentada a partir dos registradores empregados, sem tratar esse valor como medição independente da frequência de portadora do controle. O alvo funcional é um segundo ESP32 com LED, comissionado na mesma fabric utilizada pelo gateway. Os ensaios verificam separadamente o reconhecimento RF, a confirmação Matter e a atuação observada no LED.

Excluir a exigência de analisador de espectro como etapa necessária da validação atual. Caso seja mantida a observação histórica do PPA, tratá-la em subseção distinta, sem transferir sua frequência para o controle atual.

### 4.12 Arquitetura — página física 22

> A arquitetura contém um controle transmissor, um gateway receptor e um alvo Matter. O CC1101 entrega ao ESP32 a sequência digital demodulada. O firmware interpreta o formato previamente selecionado e verifica a correspondência com os códigos cadastrados. Quando um código válido é aceito, o gateway solicita a ação On ou Off ao alvo Matter vinculado. O servidor do alvo processa o comando e controla a saída conectada ao LED.
>
> A configuração local permite cadastrar e excluir os códigos A/B. O computador também é utilizado no comissionamento e na configuração inicial da comunicação Matter. Depois dessa preparação, o fluxo de acionamento não depende de um aplicativo de computador intermediando cada pressão do controle. O gateway utiliza a rede local para contatar o alvo.

Citar a nova Figura 2 imediatamente antes de inseri-la e explicar as setas operacionais e de configuração conforme o item 7.

### 4.13 Recepção e processamento RF — páginas físicas 22–23

> O tratamento RF foi delimitado ao formato observado no controle de ensaio. O decodificador nativo considera mensagens de 24 bits, polaridade não invertida e relações temporais compatíveis com os símbolos e o sincronismo do perfil selecionado. O programa não realiza reconhecimento genérico de todos os protocolos de código fixo. O cadastro altera os valores dos comandos aceitos, mas não modifica automaticamente o decodificador nem os parâmetros de recepção.
>
> Na implementação, as transições digitais são encaminhadas por uma rotina de interrupção para uma fila, sendo a interpretação realizada em tarefa separada. O filtro exige duas mensagens iguais próximas antes de emitir uma ação e utiliza um intervalo de silêncio para permitir uma nova ação do mesmo código. Esses critérios são decisões do firmware e não equivalem a uma garantia universal de uma ação por pressão em qualquer condição de rádio.

Detalhamento de projeto a incluir no capítulo de desenvolvimento: duas mensagens para aceitação; intervalo de 300 ms para rearme do mesmo código; descarte de amostras com atraso superior a 500 ms; quebra da sequência quando detectada perda na fila. Os números provêm do código autoral consultado, não da bibliografia. `lost_edges` conta falhas na inserção da fila e não todos os quadros RF perdidos.

### 4.14 Cadastro e armazenamento — páginas físicas 23–24

> O cadastro mantém dois códigos independentes, A e B, associados respectivamente às funções de ligar e desligar. O operador abre uma janela local de aprendizado e pressiona o botão desejado. Após a aceitação de mensagens compatíveis, o valor é salvo em armazenamento não volátil. O firmware recusa código zero e a atribuição do mesmo valor aos dois botões.
>
> A persistência utiliza chaves no namespace rf_map da NVS do ESP-IDF [T5]. A exclusão funcional é realizada gravando valores que desabilitam os dois códigos. Ela não representa uma exclusão criptográfica ou sanitização da memória flash. O recadastro permite restaurar as associações sem recompilar a aplicação.
>
> A configuração está disponível pelo console local. Foi desenvolvido adicionalmente um configurador USB em Python, com Tkinter e pySerial [T9–T10], que envia os mesmos comandos e apresenta os registros retornados. A comprovação de funcionamento do cadastro pelo console deve ser distinguida da validação física da interface gráfica, a ser documentada quando executada.

Não manter as afirmações de seleção de tipo de equipamento, criação de endpoints por cadastro, mapeamento arbitrário ou aplicativo móvel.

### 4.15 Integração Matter — página física 24

**Novo título:** Integração Matter: cliente OnOff, alvo e configuração de acesso.

> A integração foi organizada com dois nós Matter. O gateway utiliza um endpoint com funcionalidade de cliente OnOff, enquanto o alvo contém o servidor desse cluster. O reconhecimento de A gera uma solicitação On, e o reconhecimento de B gera uma solicitação Off. O comissionamento insere os nós na fabric utilizada no ensaio. O binding identifica o destino dos comandos e a lista de controle de acesso do alvo autoriza a atuação do gateway.
>
> O protótipo não cria um endpoint bridged para cada controle cadastrado. A função de integração é a tradução de códigos RF em solicitações a um servidor Matter remoto. O termo gateway é empregado nesse sentido funcional; não indica a implementação do modelo específico de Matter Bridge.

Documentar essa decisão como arquitetura autoral e registrar sua derivação do exemplo `light_switch` [T4], sem atribuí-la ao artigo [E1].

### 4.16 Fluxo RF–Matter — páginas físicas 24–25

> O fluxo inicia com a transmissão do controle e a recepção pelo CC1101. Após decodificar mensagens compatíveis, o firmware verifica a correspondência com A ou B e aplica o filtro de repetições. Códigos não cadastrados não geram solicitação de atuação durante a operação normal. Para um código aceito, o gateway solicita a ação correspondente ao alvo vinculado. O resultado da interação e a atuação física são observados separadamente.
>
> A confirmação de enfileiramento no gateway não comprova a execução no destino. Uma resposta Matter de sucesso fornece evidência do resultado da interação com o servidor; a mudança do LED constitui a observação física do ensaio. A Figura 3 apresenta essa sequência e identifica o ramo de descarte dos códigos desconhecidos.

### 4.17 Substituição de 3.4.5 — páginas físicas 25–26

**Novo título:** Verificação isolada da comunicação Matter.

> Antes de integrar a entrada RF, a comunicação Matter foi verificada por comandos enviados ao alvo e por comandos locais do gateway. O teste pelo console solicita On/Off sem depender da recepção do controle e permite investigar separadamente a rede, o vínculo e as permissões. Após essa verificação, o reconhecimento RF foi utilizado para iniciar a mesma ação no alvo. O procedimento reduz a ambiguidade entre falhas da recepção RF e falhas da comunicação Matter.

Excluir a Figura 4 atual da descrição executada. A emissão RF acionada por Matter pode ser descrita brevemente nos trabalhos futuros, identificada como extensão não implementada no fluxo integrado.

### 4.18 Estado e confirmação — página física 26

**Novo título:** Solicitação de ação, resposta Matter e atuação física.

> O gateway identifica a função solicitada pelo controle e envia o comando correspondente ao alvo. O estado funcional utilizado para a atuação pertence ao servidor OnOff do segundo ESP32. A aplicação não deve tratar o último código RF recebido como confirmação do estado físico do LED.
>
> Os registros distinguem a pressão reconhecida, a solicitação aceita localmente e a resposta da interação Matter. A resposta não fornece uma medição independente do instante físico de iluminação. Por essa razão, a validação funcional inclui a observação do LED. Utilizam-se comandos independentes On e Off para evitar que repetições de uma alternância escondam a relação entre a ação solicitada e o estado esperado.

**Complemento sobre pressões repetidas — inserir nesta subseção:**

> A manutenção do estado nas sequências A/A e B/B é compatível com o emprego de comandos de estado definido. Repetir On conserva o estado ligado e repetir Off conserva o estado desligado, quanto ao atributo OnOff [T12]. Essa propriedade é distinta da supressão de mensagens RF repetidas pelo filtro do gateway. Uma nova pressão pode originar uma nova solicitação sem provocar uma mudança visível no LED.

Não escrever que o gateway “identifica o estado anterior e o atual e decide não enviar o comando”. Nos fontes consultados, `PressGate` acompanha código e tempo de recepção, não o estado remoto do LED; o alvo aplica o valor recebido ao GPIO. Não há evidência de um algoritmo adicional de comparação prévia de estado no gateway.

Não afirmar assinatura de atributos ou sincronização automática do estado do alvo sem confirmar que esse recurso foi habilitado e testado na configuração utilizada.

### 4.19 Limites de segurança — página física 27

> O protótipo utiliza códigos RF reproduzíveis e não acrescenta autenticação criptográfica à interface do controle legado. Uma transmissão compatível com um código cadastrado pode ser novamente reconhecida pelo gateway. O comissionamento e as permissões Matter pertencem à comunicação com o alvo e não eliminam essa limitação da entrada RF. A demonstração foi delimitada a um alvo com LED, sem comprovar adequação a funções críticas de controle de acesso. O suporte a código rolante permanece fora da implementação.

Manter a discussão conceitual de replay em 2.4.2 com [E3]. Evitar transformar o estudo de segurança dessa referência em avaliação de segurança do protótipo.

### 4.20 Resultados — página física 28 e novas subseções

O capítulo atual contém apenas uma observação de outro controle. Substituir a centralidade de 4.1 por uma organização de resultados do protótipo atual:

**Caracterização digital do controle de ensaio — texto sugerido:**

> Nos registros de recepção apresentados, o botão A foi associado ao valor decimal 14363809 e o botão B ao valor 14363810. Ambos foram registrados com comprimento de 24 bits e classificação de formato 1 no diagnóstico com rc-switch. As amostras apresentadas indicaram tempos-base estimados de aproximadamente 333–334 µs. Esses dados descrevem o exemplar e as condições de captura, não uma especificação universal de controles EV1527.

Antes de incorporar: anexar o log de origem, identificar o programa de diagnóstico e informar a quantidade efetiva de amostras. Não escrever “média de 333 µs” sem calcular a média de uma coleta identificada.

**Integração funcional — texto sugerido:**

> Nos ensaios de validação funcional do fluxo RF–Matter, foram realizadas 50 tentativas de acionamento em cada uma das distâncias de 1, 3 e 5 m entre o controle remoto e o gateway. Conforme os resultados informados pelo autor, todas as tentativas atenderam ao critério funcional observado, correspondente ao estado esperado do LED para a função solicitada, resultando em uma taxa observada de sucesso de 100% em cada condição. O conjunto totalizou 150 tentativas, sem falhas funcionais relatadas. Esses resultados demonstram o funcionamento do protótipo nas distâncias e nas condições efetivamente ensaiadas, sem estabelecer alcance máximo ou garantia de ausência de falhas em outras situações.

A Tabela R1 organiza as contagens por distância e distingue os dados informados dos percentuais calculados. Sua finalidade é permitir a conferência dos denominadores de cada condição.

**Tabela R1 — Resultados agregados da validação funcional por distância**

| Distância controle–gateway | Tentativas informadas | Sucessos informados | Falhas funcionais relatadas | Taxa observada de sucesso |
|---|---:|---:|---:|---:|
| 1 m | 50 | 50 | 0 | 100% |
| 3 m | 50 | 50 | 0 | 100% |
| 5 m | 50 | 50 | 0 | 100% |
| Total descritivo | 150 | 150 | 0 | 100% |

Fonte: elaboração do autor a partir das contagens de ensaio informadas em 24/11/2026. Total e percentuais calculados nesta revisão. Renumerar a tabela ao incorporá-la à monografia.

A taxa é `100 × sucessos/tentativas`, por condição. O total é descritivo e não pressupõe ensaios independentes ou amostragem aleatória. As contagens não são medidas de perda de quadros RF ou de pacotes IP. Não foram informadas latências, retransmissões por tentativa ou confirmação de recebimento de cada pressão repetida.

**Pressões repetidas do mesmo botão — texto sugerido para subseção dos resultados:**

> Nos testes complementares de pressões sucessivas do mesmo botão, observou-se a manutenção do estado correspondente à função solicitada: A preservou o LED ligado e B preservou o LED desligado, sem alternância indevida. O comportamento é compatível com o uso de comandos On e Off, em lugar de Toggle, quanto ao estado OnOff do alvo [T12]. A observação visual, entretanto, não permite concluir que uma nova solicitação foi suprimida ou que o gateway realizou leitura e comparação prévia do estado remoto.

O número de repetições A/A e B/B não foi informado; apresentar esse resultado como observação qualitativa, sem percentual específico. Não confundir nova pressão do usuário com os vários quadros emitidos durante uma única pressão. A verificação de recepção de uma nova pressão que solicita um estado já existente exige registro correspondente de reconhecimento ou da interação.

**Compatibilização com os registros anteriores:** os logs Matter já apresentados apoiam a explicação do fluxo e de suas respostas, mas não devem ser tratados automaticamente como os registros individuais de todas as 150 tentativas agora informadas. Arquivar a planilha de contagem e as condições dos novos ensaios, quando disponíveis.

**Cadastro e persistência — texto condicionado à organização dos registros:**

> A exclusão dos códigos desabilitou o acionamento por A e B. O recadastro restabeleceu a associação aos comandos de ligar e desligar. O procedimento de reinicialização foi utilizado para verificar a permanência do cadastro, distinguindo essa verificação da simples recuperação dos valores iniciais compilados no firmware.

Registrar uma sequência verificável: aprender, consultar, reiniciar, consultar; excluir, reiniciar, confirmar desabilitação; recadastrar. Se faltarem logs, marcar o resultado como observação do operador e não como teste automaticamente certificado.

**Exploração espectral anterior — opção de texto:**

> Uma etapa exploratória anterior utilizou um controle PPA Zap Pop 2 e registrou uma componente próxima de 433,968 MHz. Essa observação refere-se a outra unidade e não foi utilizada para determinar a frequência de portadora do controle empregado na validação funcional. A ausência de todos os parâmetros de medição limita sua interpretação.

Esse parágrafo é opcional; pode ir para apêndice ou ser retirado por falta de contribuição ao resultado atual. Não substituir a frequência do PPA por uma frequência calculada dos registradores do CC1101 e apresentá-la como medição espectral.

### 4.21 Conclusão e trabalhos futuros — capítulo a acrescentar

**Proposta de núcleo para a conclusão, após incluir as evidências:**

> A implementação demonstra a possibilidade de utilizar um controle de código fixo como entrada para o acionamento de um alvo Matter por meio de um gateway com ESP32 e CC1101. Nas condições reportadas, as 50 tentativas realizadas em cada distância de 1, 3 e 5 m foram consideradas bem-sucedidas pelo critério funcional adotado, totalizando 150 tentativas sem falhas relatadas. Nas verificações complementares com o mesmo botão, observou-se a manutenção do estado comandado. A conclusão restringe-se ao perfil e à montagem ensaiados, sem estabelecer compatibilidade universal, alcance máximo ou ausência de perdas de comunicação. Não foram apresentados resultados de latência.

**Trabalhos futuros sugeridos:** integração Matter→RF com receptor compatível; modelo de ponte Matter; cadastro de múltiplos dispositivos; interface móvel ou de rede; ampliação de perfis RF; avaliação quantitativa da instrumentação de desempenho. Separar “capacidade do CC1101”, “programa de TX de bancada” e “caminho inverso integrado” se o TX opcional for mencionado.

## 5. Ajustes pontuais na fundamentação

### 5.1 Equações e contexto RF

As equações de Shannon–Hartley e Friis, na página física 11, não são aplicadas nos procedimentos ou nos resultados atuais e aparecem sem referência resolvida. Recomenda-se removê-las deste recorte, mantendo a discussão qualitativa de obstáculos, orientação e condições de recepção. Se forem mantidas, acrescentar bibliografia específica e explicar qual cálculo será realizado. Não inventar potência, ganhos de antena, figura de ruído ou relação sinal-ruído para preencher um modelo.

A informação regulatória pode permanecer resumida. A página oficial do Ato nº 14.448 identifica o ato como de 2017 e contém redações/alterações posteriores. A referência atual “ANATEL, 2018” precisa ser conferida contra o documento efetivamente citado. Isso não equivale a uma declaração de conformidade do protótipo; não houve ensaio de homologação nesta revisão.

### 5.2 Código fixo e identificação

Na seção 2.4.1, substituir o parágrafo que promete o fluxo inverso por:

> A repetibilidade lógica permite cadastrar um comando e reconhecê-lo em recepções posteriores, mesmo com pequenas variações de duração. Neste trabalho, essa propriedade é utilizada para associar os botões do controle a ações no alvo Matter. A interpretação do formato é previamente delimitada pelo firmware; o cadastro não representa descoberta automática de protocolos.

A reprodução RF pode ser mencionada apenas como possibilidade conceitual ou trabalho futuro. Não atribuir ao parser nativo suporte a todas as famílias atendidas pela biblioteca de diagnóstico.

### 5.3 Matter e distinção de papéis

**Título proposto para 2.6.3:** Gateway de comandos e distinção em relação à Matter Bridge.

> Um gateway pode traduzir uma entrada de outra tecnologia em comandos de uma aplicação Matter. Essa função deve ser distinguida da representação de dispositivos legados por uma Matter Bridge. No protótipo deste trabalho, o controle RF fornece a entrada para um cliente OnOff, que solicita ações a um alvo remoto. O cadastro dos botões não cria dispositivos bridged nem transforma o controle RF em um nó Matter independente.

Acrescentar à fundamentação, com referência oficial de modelo de dados e do exemplo utilizado: conceito de cliente e servidor de cluster; comando versus atributo; comissionamento e fabric; binding; autorização por ACL. Não basta manter uma explicação de endpoints sem explicar como os dois nós interagem.

### 5.4 Elementos que permanecem

Preservar, com revisão de citações: contexto de heterogeneidade, diferença entre modulação e codificação, repetibilidade do código fixo, limites de replay, breve contextualização de rolling code e transporte IP do Matter. Remover redundâncias que repetem a promessa de bridge ou de bidirecionalidade.

### 5.5 Configuração e funcionamento Matter — acréscimo decorrente do Ponto 2

**Verificação do PDF atual:** há descrição geral do modelo de dados em 2.6.1 (página física 15), das tecnologias de rede e participação do BLE em 2.6.2 (páginas físicas 15–16) e uma menção ao comissionamento em 2.7 (páginas físicas 16–17). A seção 3.4.3 (página física 24) ainda trata de uma ponte proposta. Não há uma exposição suficiente da configuração e operação dos dois nós do protótipo. No mapeamento anterior, 4.15 e 5.3 já indicavam esse acréscimo, mas sem detalhar todas as etapas.

**Organização recomendada:** criar na fundamentação, após tecnologias de rede, “Comissionamento e operação de dispositivos Matter”. No capítulo de desenvolvimento, acrescentar “Configuração Matter da bancada”. Manter a distinção entre o processo geral do protocolo e a sequência efetivamente utilizada. Referências: [E1], [T4], [T11] e [T13].

**Texto conceitual sugerido:**

> A preparação de dispositivos Matter envolve um commissioner, responsável por conduzir sua inclusão administrativa em uma fabric. A comunicação inicial utiliza autenticação baseada no código de configuração, com estabelecimento de sessão PASE. O procedimento também contempla atestação do dispositivo e instalação de credenciais operacionais. A comunicação operacional utiliza sessões autenticadas por certificados, estabelecidas por CASE [E1]. Esses mecanismos são conduzidos pela pilha Matter; a validação funcional deste trabalho não constitui uma auditoria independente de sua implementação criptográfica.

> A conexão à rede e o comissionamento são operações distintas. No caminho on-network utilizado na bancada, os dispositivos foram previamente conectados ao Wi-Fi e depois comissionados por IP com o chip-tool. Portanto, não é necessário descrever o envio das credenciais Wi-Fi por BLE como uma etapa realizada nesse ensaio [T13]. A descoberta de dispositivos e serviços permite localizar os nós na rede; a configuração posterior de acesso e destino estabelece quais ações o gateway está autorizado a solicitar e a qual alvo elas se dirigem [T4, T11].

A Tabela M1 relaciona a preparação e a execução normal da bancada. Ela evita confundir cadastro RF, inclusão Matter e autorização de comando. Fonte: elaboração do autor a partir das referências indicadas e da configuração usada no protótipo.

**Tabela M1 — Etapas de configuração e operação do protótipo**

| Etapa | Finalidade e funcionamento | Aplicação na bancada |
|---|---|---|
| 1. Modelo da aplicação | Definir funcionalidades por endpoints e clusters. | Gateway com cliente OnOff; segundo ESP32 com servidor OnOff e LED. |
| 2. Conectividade e descoberta | Fornecer conectividade IPv6 e localizar os serviços Matter anunciados na rede. | Conexão Wi-Fi dos dois nós; descoberta no procedimento on-network. |
| 3. Comissionamento e fabric | Incluir cada nó no domínio administrativo, com identidade e credenciais operacionais. | chip-tool como commissioner; IDs distintos para gateway e alvo, na mesma fabric do ensaio. |
| 4. ACL no alvo | Autorizar sujeitos e operações; concessão de privilégio apropriado à solicitação. | Permissão do gateway para operar OnOff no endpoint do alvo, mantendo a administração existente [T11]. |
| 5. Binding no gateway | Registrar o destino da ação do cliente. | Vínculo unicast para o nó e endpoint do alvo, associado ao cluster OnOff [T4]. |
| 6. Cadastro RF | Associar os códigos de entrada às funções predefinidas. | A→On e B→Off em NVS; procedimento autoral distinto do commissioning. |
| 7. Operação normal | Receber RF, reconhecer o código, solicitar o comando e obter resposta. | Cliente inicia a interação; o alvo processa On/Off e aciona o LED. |
| 8. Verificação | Distinguir solicitação, resultado da interação e observação física. | Logs no gateway e observação do LED; mesma função repetida mantém o estado comandado. |

**Texto para o desenvolvimento, complementando 4.15:**

> Na bancada, o gateway foi identificado pelo Node ID 0x7283 e o alvo pelo Node ID 0x5164, ambos no domínio administrativo usado pelo chip-tool. O cliente local e o servidor remoto utilizaram o endpoint 1 e o cluster OnOff, de identificador 0x0006. Esses valores identificam a configuração do ensaio e não são constantes universais do Matter. A ACL foi configurada no alvo para autorizar a atuação do gateway; o binding foi configurado no gateway para indicar o destino das solicitações. A operação normal permaneceu direta entre os dois nós pela rede local, sem exigir que o processo chip-tool intermediasse cada pressão.

Não é necessário repetir o comissionamento a cada comando ou reconexão quando as credenciais e configurações persistem. O estabelecimento de sessão operacional pode ser realizado ou reutilizado pela pilha. A existência dessas respostas IP não transforma o caminho RF do protótipo em comunicação bidirecional. Não afirmar que foram desenvolvidos mecanismos PASE/CASE próprios ou que todos os detalhes da atestação foram testados isoladamente.

**Fontes adicionais para incorporar ao `.bib`:**

- **[T11] PROJECT CHIP / CONNECTEDHOMEIP.** *Access Control Guide*. Referência para ACL, sujeitos, alvos e privilégios. Disponível em: https://project-chip.github.io/connectedhomeip-doc/guides/access-control-guide.html. Acesso em: 24 nov. 2026.
- **[T12] CONNECTIVITY STANDARDS ALLIANCE.** *Matter Application Cluster Specification*, versão 1.0, 2022, seção 1.5.7, especialmente Off, On e Toggle. Referência para o comportamento do atributo OnOff, não para atribuir ao firmware uma revisão específica da especificação. Disponível em: https://csa-iot.org/wp-content/uploads/2022/11/22-27350-001_Matter-1.0-Application-Cluster-Specification.pdf. Acesso em: 24 nov. 2026.
- **[T13] ESPRESSIF SYSTEMS.** *ESP-Matter — FAQs*, seção Device commissioning using chip-tool. Referência para comissionamento on-network de um dispositivo previamente conectado. Disponível em: https://docs.espressif.com/projects/esp-matter/en/latest/esp32/faq.html. Acesso em: 24 nov. 2026.

[E1] já consta na bibliografia do PDF e discute configuração Matter. [T4] documenta a configuração cliente-alvo por binding e acesso. Os parágrafos acima não transportam a experiência com aplicativo Xiaomi e BLE de [E1] para a bancada, que utilizou outro caminho.

## 6. Estrutura proposta para a monografia revisada

1. Introdução: contexto, justificativa, problema, objetivos e delimitação.
2. Fundamentação: RF em 433 MHz, ASK/OOK, código fixo, interoperabilidade e interação cliente-servidor Matter.
3. Metodologia: requisitos, componentes, controle selecionado, arquitetura e critérios de validação funcional.
4. Desenvolvimento: montagem; diagnóstico SPI/RF; parser nativo; cadastro e NVS; cliente/alvo Matter; comissionamento/binding/ACL; interface local.
5. Resultados e discussão: captura do controle; testes Matter isolados; integração RF–Matter; cadastro/exclusão/persistência; limitações.
6. Conclusão e trabalhos futuros.
7. Referências e apêndices com versões, trechos de logs, esquema/pinagem e roteiro dos ensaios.

A taxa observada de sucesso funcional por distância já pode ser apresentada na Tabela R1, com base nas contagens declaradas. A instrumentação adicional de latência continua pendente de validação física e pode ser descrita em apêndice como desenvolvimento em andamento. Não usar a existência dessa taxa funcional para afirmar que as métricas instrumentadas foram coletadas. Caso novos ensaios sejam concluídos, revisitar conjuntamente objetivos, método, resumo e resultados.

## 7. Figuras e tabelas: o que substituir

**Figura 1 — página física 18.** Trocar os blocos por: requisitos/montagem; SPI e recepção isolada; cadastro persistente; Matter isolado e vínculo; integração RF–Matter; verificação funcional e documentação. Explicar que a sequência localiza falhas por subsistema. Fonte: elaboração do autor.

**Figura 2 — página física 22.** Incluir controle RF, CC1101, gateway ESP32, alvo ESP32 e LED. A seta RF é somente controle→CC1101. Separar a saída digital GDO2→ESP32 da SPI de configuração. Mostrar solicitação Matter ao alvo e resposta no domínio IP, sem desenhar retorno RF. O configurador USB e o commissioner aparecem como caminhos de configuração; não como servidores obrigatórios a cada pressão. A figura deve tornar visível a diferença entre plano operacional e configuração. Fonte: elaboração do autor.

**Figura 3 — página física 25.** Substituir “Atualizar atributo ou gerar evento Matter” por “Solicitar On/Off ao alvo vinculado”. Após isso, mostrar resposta Matter e observação do LED como evidências diferentes. O ramo de código desconhecido deve descartar a ação. Explicar o filtro de repetições no texto.

**Figura 4 — página física 25.** Retirar o caminho Matter→RF do capítulo de arquitetura implementada. Se reaproveitada em trabalhos futuros, alterar legenda para proposta de extensão e declarar que não foi validada no protótipo integrado.

**Tabela 1 — página física 19.** Substituir pela tabela de requisitos em 4.9. Acrescentar uma tabela de pinagem do hardware no desenvolvimento, indicando números GPIO e identificação do módulo comercial, com fonte de autoria própria. Não copiar o pinout do CI CC1101 como se fosse o pinout do módulo comprado.

**Tabela de resultados a acrescentar.** Colunas recomendadas: teste; procedimento; resposta de software; observação física; evidência arquivada; limitação. Acrescentar a Tabela R1 com os 50 sucessos em 50 tentativas por distância informados pelo autor, além da tabela qualitativa dos demais testes. Não preencher latências ou números de repetições A/A–B/B não informados. As tabelas permitem demonstrar o atendimento dos objetivos sem misturar contagens, observações e medições de tempo.

## 8. Bibliografia: manter, corrigir e acrescentar

### 8.1 Referências existentes e seu papel

| Código | Referência no PDF | Encaminhamento e limite de uso |
|---|---|---|
| E1 | Mota, Serôdio e Valente (2024) | Manter como estudo de acessório Matter com ESP32-S3 e ferramentas Espressif. Não atribuir ao artigo nosso parser RF, CC1101 ou NVS. |
| E2 | Belli, Barsocchi e Palumbo | Manter para contexto de interoperabilidade e Matter. Há ano online 2023 e volume 25 de 2024; normalizar conforme versão bibliográfica escolhida. |
| E3 | Ghanem (2022) | Manter para contexto de código fixo/rolante e segurança de controles; não como avaliação de segurança deste protótipo. |
| E4 | Ferreira e Ribeiro (2018) | Manter como aplicação de RF em monitoramento. Corrigir o título importado “View of Analysis...” para o título do artigo. Não transferir suas frequências, perdas ou alcance para nossa montagem. |
| E5 | Ouldzira et al. (2019) | Referência de contexto RF. A página editorial foi localizada, mas o acesso ao conteúdo ficou inconsistente nesta consulta; não foi usada para sustentar novo procedimento técnico. |
| E6 | Zegeye, Jemal e Kornegay (2023) | Manter se utilizado na revisão do Matter. Conferir autores, DOI e versão em acesso público; o link atual usa proxy institucional. Conteúdo completo não revalidado nesta revisão. |
| E7 | Kang et al. (2015) | Pode apoiar o contexto de transmissores/modulação se o trecho for conferido no artigo. O título trata de monitoramento de pneus, não do nosso decodificador. Não foi usado para justificar novos parâmetros. |
| E8 | Anatel, Resolução 680 e Ato 14.448 | Manter contexto brasileiro com ato/ano corretos e atenção a alterações posteriores. Não afirmar homologação ou conformidade medida do gateway. |
| E9 | Teleco/Bezerra, Dimarket, Huang/MokoSmart, Moeshouse, Schuster, Tele-Radio e página geral de espectro Anatel | Rever pertinência. Várias entradas não aparecem citadas no corpo extraído. Retirar as não utilizadas da lista final ou justificar sua função. Textos comerciais não devem substituir datasheets/SDKs. A revisão não certifica o conteúdo completo dessas entradas. |

### 8.2 Referências técnicas ausentes que precisam entrar

Estas fontes sustentam a construção dos programas e a interpretação do hardware. Não são resultados experimentais. Os identificadores T1–T13 são marcadores desta revisão, não chaves BibTeX existentes. T11–T13 foram acrescentados em 5.5 para fundamentar configuração, acesso e comportamento OnOff.

**[T1] TEXAS INSTRUMENTS.** *CC1101: Low-Power Sub-1 GHz RF Transceiver*. Documento SWRS061I, revisão I. Suporte para registradores, interface SPI, ASK/OOK e modo serial assíncrono. Consultar especialmente a seção 27.1 para operação assíncrona. Disponível em: https://www.ti.com/lit/ds/symlink/cc1101.pdf. Acesso em: 24 nov. 2026.

**[T2] HELLAN, Sverre; TEXAS INSTRUMENTS.** *CC110x/CC111x OOK/ASK Register Settings*. Design Note DN022, SWRA215E. Orientação sobre AGC e recepção OOK/ASK; não é evidência de otimização concluída do protótipo. Disponível em: https://www.ti.com/lit/an/swra215e/swra215e.pdf. Acesso em: 24 nov. 2026.

**[T3] ESPRESSIF SYSTEMS.** *ESP32-WROOM-32 Datasheet*. Versão 3.8. Características do módulo e condições elétricas; distinguir o módulo da placa de desenvolvimento efetivamente montada. Disponível em: https://documentation.espressif.com/esp32-wroom-32_datasheet_en.html. Acesso em: 24 nov. 2026.

**[T4] ESPRESSIF SYSTEMS.** *ESP-Matter — Light Switch example*. Revisão `b43e5a8808f6c3cafa33fd5bfa1576bf74dc2fb7`, arquivos `README.md`, `app_main.cpp`, `app_driver.cpp`; complementar com `esp_matter_client.h/.cpp`. Repositório: https://github.com/espressif/esp-matter/tree/b43e5a8808f6c3cafa33fd5bfa1576bf74dc2fb7/examples/light_switch. Guia geral: https://docs.espressif.com/projects/esp-matter/en/latest/esp32/developing.html. Acesso em: 24 nov. 2026. A revisão do código deve ser citada separadamente do guia mutável.

**[T5] ESPRESSIF SYSTEMS.** *ESP-IDF Programming Guide v6.0.2 — Non-Volatile Storage Library*. Persistência chave-valor e operações NVS. Disponível em: https://docs.espressif.com/projects/esp-idf/en/v6.0.2/esp32/api-reference/storage/nvs_flash.html. Acesso em: 24 nov. 2026.

**[T6] SUI77 e colaboradores.** *rc-switch*. Versão 2.6.4, arquivo `RCSwitch.cpp`. Referência de software da etapa de diagnóstico. O protocolo 1 da biblioteca descreve relações de pulsos; não prova o fabricante do chip do controle. Disponível em: https://github.com/sui77/rc-switch/tree/2.6.4. Acesso em: 24 nov. 2026.

**[T7] LSATAN e colaboradores.** *SmartRC-CC1101-Driver-Lib*. Versão 2.5.7, revisão `b8c6af4c7c2214cd77a4e9b2e2cb37b24b393605`. Driver utilizado na etapa Arduino de bancada. Não declarar essa biblioteca como dependência executada pelo adaptador ESP-IDF nativo. Disponível em: https://github.com/LSatan/SmartRC-CC1101-Driver-Lib/tree/b8c6af4c7c2214cd77a4e9b2e2cb37b24b393605. Acesso em: 24 nov. 2026.

**[T8] ESPRESSIF SYSTEMS.** *ESP-IDF Programming Guide v6.0.2 — SPI Master Driver; GPIO & RTC GPIO*. Referências para interfaces e interrupções usadas pelo firmware nativo. Disponíveis em: https://docs.espressif.com/projects/esp-idf/en/v6.0.2/esp32/api-reference/peripherals/spi_master.html e https://docs.espressif.com/projects/esp-idf/en/v6.0.2/esp32/api-reference/peripherals/gpio.html. Acesso em: 24 nov. 2026. Criar entradas distintas no `.bib` se citadas separadamente.

**[T9] PYTHON SOFTWARE FOUNDATION.** *tkinter — Python interface to Tcl/Tk*. Interface gráfica do configurador. Disponível em: https://docs.python.org/3/library/tkinter.html. Acesso em: 24 nov. 2026. Registrar a versão realmente utilizada no computador de teste, não a versão atual da página como se fosse a da execução.

**[T10] PYSerial.** *pySerial API*. Versão 3.5. Comunicação serial do configurador. Disponível em: https://pyserial.readthedocs.io/en/latest/pyserial_api.html. Acesso em: 24 nov. 2026.

**Fonte ainda a confirmar:** documento primário do codificador EV1527 correspondente à unidade. O anúncio e a classificação do rc-switch não substituem identificação física do CI ou documentação do fabricante. Até essa confirmação, escrever “controle comercializado como EV1527” e restringir conclusões ao formato capturado.

### 8.3 Relação entre bibliografia e códigos construídos

| Parte do sistema | Base efetivamente pertinente | Natureza da contribuição |
|---|---|---|
| Teste SPI e configuração do rádio | T1, T3, T8 | Programa de diagnóstico autoral apoiado em interfaces documentadas. |
| Diagnóstico RF Arduino | T6, T7 | Uso de bibliotecas de terceiros, com versões identificadas. |
| Ajustes de recepção | T1, T2 e captura real | Configuração experimental; não declarar ajuste universalmente ótimo. |
| `ev1527.hpp` e filtro de repetições | Formato observado, T6 e código autoral | Implementação nativa restrita; limiares são decisões do projeto. |
| `rf_adapter.cpp` e armazenamento | T1, T4, T5, T8 | Integração autoral entre rádio, tarefas, cadastro e cliente Matter. |
| Alvo Matter com LED | T4 e GPIO ESP-IDF | Adaptação do modelo de aplicação para ensaio observável. |
| Preparadores, configuração de ACL/binding | T4 e APIs do SDK fixado | Automação de preparação e configuração da bancada. |
| Configurador USB | T9, T10 e protocolo de console autoral | Interface de computador que reutiliza operações do firmware. |
| Testes de software | Fontes e casos de teste autorais | Verificam propriedades do programa; não provam atuação física ou desempenho RF. |
| Instrumentação de desempenho | Callbacks do SDK e código autoral adicional | Desenvolvimento entregue, ainda sem comprovação de execução física nesta revisão. |

Os artigos existentes motivam o problema e posicionam a pesquisa. Não é correto afirmar que todos os programas foram extraídos desses artigos ou que os resultados deles validam nosso gateway.

### 8.4 Consulta realizada e limitações de acesso

Foram abertos: o artigo de Mota et al.; o resumo editorial de Ferreira e Ribeiro; o registro institucional e resumo de Ghanem; o registro institucional de Belli et al.; documentação Espressif/TI/Python/pySerial; e páginas oficiais dos atos Anatel. O acesso à página de Ouldzira apresentou inconsistência. Para os fontes hospedados no GitHub, a leitura web encontrou bloqueios; os arquivos fixados de `light_switch`, rc-switch e SmartRC foram obtidos do servidor de fontes e conferidos localmente. A avaliação das referências comerciais, de Kang e de Zegeye não foi aprofundada; nenhuma nova afirmação técnica deste relatório depende delas.

## 9. Pendências de citação, forma e integridade

1. Resolver as **19 ocorrências de grupos de “??”** encontradas no texto extraído. Elas aparecem em justificativa, regulação, equações, CC1101, Matter, esp-matter e arquitetura. Onde o parágrafo sair, remover também a citação pendente; nos demais, inserir referência efetiva.
2. Retirar o texto solto **“abntex2-optionsreferencias”** antes das referências. A correção precisa ser feita no fonte LaTeX; o PDF sozinho não permite identificar com segurança o comando que o originou.
3. Rever a hierarquia que gerou **1.0.1–1.0.4**. Usar níveis coerentes de seção para justificativa, problema e objetivos, conforme o modelo institucional adotado; regenerar o sumário.
4. Corrigir concordância na folha de rosto: “Trabalho de conclusão de curso **apresentado**...”. Conferir demais elementos obrigatórios com o modelo institucional, sem presumir que todos estejam ausentes por erro, pois o PDF pode ser parcial.
5. Normalizar capitalização e acentuação de autores, incluindo “Serôdio”; separar título do periódico, volume, número, artigo/páginas e data. A entrada atual de Mota inclui texto importado da página como “Electronics 2024, Vol. 13, Page 2217”.
6. Conferir entradas não citadas e o uso eventual de `nocite` no `.bib`/LaTeX. A ausência de citação foi observada no corpo extraído, não certificada por inspeção do fonte.
7. Citar cada figura/tabela no corpo, explicar sua função e identificar autoria. Atualizar legendas e referências cruzadas após renumeração.
8. Acrescentar versão/hash do firmware efetivamente gravado, SDK, configuração e perfil RF aos apêndices. A cópia de fontes consultada não substitui arquivar a revisão exata que produziu os ensaios.

## 10. Evidências e condições a arquivar antes de fechar resultados e conclusão

As contagens de 50/50 por distância foram fornecidas pelo autor e já foram incorporadas. Ainda é recomendável registrar a data dos ensaios, critério de sucesso, distribuição A/B, orientação, obstáculos, duração/intervalo das pressões e identificação da montagem. A informação ausente não invalida sua apresentação como resultado agregado relatado, mas limita a reprodutibilidade e a interpretação de confiabilidade. Não reconstruir essas condições por suposição.

- Log original da captura do EV1527, com identificação dos botões e condições da coleta.
- Logs do gateway e, quando disponíveis, do alvo, acompanhados da observação física do LED.
- Registro de comissionamento, binding e ACL, com credenciais de rede e segredos removidos da versão pública.
- Registro do ciclo cadastro→reinicialização→consulta e exclusão→reinicialização→desabilitação.
- Fotografia/esquema da montagem e identificação das placas/módulo comercial.
- Se a GUI for declarada validada: registro de cadastro, consulta, exclusão e reconexão pelo configurador.
- Frequência nominal/documental, configuração do receptor e frequência medida apresentadas em campos distintos.
- Se houver métricas no trabalho final: CSVs reais, definição de relógios/pontos de medição, denominadores e falhas; não usar registros sintéticos dos testes automatizados como amostras do protótipo.

## 11. Ordem de edição recomendada

1. Fixar problema e objetivos do recorte RF–Matter.
2. Corrigir a arquitetura e os papéis dos nós; substituir as figuras.
3. Reescrever método e desenvolvimento a partir do código/versão efetivamente usados.
4. Organizar as evidências e redigir resultados funcionais.
5. Redigir conclusão delimitada.
6. Fechar resumo/abstract e revisar título para refletir os resultados finais.
7. Completar o `.bib`, remover citações pendentes e recompilar até estabilizar referências e sumário.

**Resultado esperado da revisão:** uma monografia coerente com um gateway de tradução de comandos RF para um alvo Matter, com cadastro persistente e demonstração funcional documentada. Ponte Matter e transmissão RF integrada permanecem separadas das funções demonstradas. A taxa observada de sucesso funcional de 100% por distância, calculada das contagens informadas, foi incorporada; medições de latência e perda de pacotes continuam sem resultados apresentados.
