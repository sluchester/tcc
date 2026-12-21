# Propostas de solução para os comentários abertos da monografia V2

**Registro histórico anterior à revisão de escopo de 24/11/2026.** As propostas desta página serviram à versão anterior. O texto atual segue [Mapeamento_Revisao_TCC_2026-11-24.md](Mapeamento_Revisao_TCC_2026-11-24.md); as validações restantes estão em [PENDENCIAS-VALIDACAO-TCC-2026-11-24.md](PENDENCIAS-VALIDACAO-TCC-2026-11-24.md).

Este documento complementa o [mapa dos 81 comentários](MAPA-COMENTARIOS-MONOGRAFIA-V2.md). Os IDs e as páginas são os do mapa. A fonte textual das propostas é o PDF revisado e os arquivos `.tex` correspondentes. As propostas foram incorporadas aos arquivos `.tex` em 23/11/2026 na medida permitida pelas evidências disponíveis. Os pontos que dependem de ensaios e da escolha do dispositivo final estão registrados no [estado da implementação](STATUS-IMPLEMENTACAO-COMENTARIOS-V2.md).

**Critério de uso.** Textos sobre implementação concluída e resultados só devem entrar na versão entregue à banca depois da execução e da conferência dos ensaios. Campos entre colchetes desta minuta exigem dados reais; não foram copiados para a monografia. Os itens fechados, como excluir uma seleção, trocar um termo ou aplicar a frase literal do professor, permanecem registrados na coluna “Mudança proposta” do mapa.

## Resumo e introdução

### 3.1, 3.2, 3.3 e 3.4 — Resumo, concisão e tempo verbal

Usar um único parágrafo, começando pela finalidade do estudo. Abaixo há uma **minuta para a monografia final**, não uma declaração de resultados já obtidos:

> Este trabalho desenvolveu e avaliou um gateway para integrar dispositivos residenciais legados de código fixo em 433 MHz a um ecossistema compatível com Matter. O protótipo utilizou um ESP32, um transceptor CC1101 e a pilha esp-matter para receber e transmitir comandos de radiofrequência e representar as funções cadastradas como pontos de extremidade Matter. Um aplicativo permitiu associar cada comando à função do dispositivo. A avaliação examinou os fluxos RF→Matter e Matter→RF em [N1] e [N2] ensaios, com taxa de sucesso de [X%] e [Y%], respectivamente, e latência [média/mediana] de [A] ms e [B] ms. Os resultados [descrever em uma frase o alcance e a principal limitação efetivamente observados].

Preencher apenas métricas medidas; se não houver latência ou taxa de sucesso confiável, substituir a frase numérica pelos resultados de fato apurados. Atualizar o *abstract* para refletir o mesmo conteúdo, números e tempo verbal. Caso este documento continue sendo uma proposta anterior aos ensaios, manter verbos prospectivos e não apresentar a minuta acima como resultado.

### 7.9 — Explicação de código rolante

Substituir a oração marcada por: “Em sistemas de código rolante, o valor transmitido para um mesmo acionamento muda entre utilizações; o receptor verifica se o novo valor pertence à sequência esperada. Isso dificulta a reutilização de uma transmissão capturada anteriormente.” Preservar a citação sobre o mecanismo logo após a explicação.

### 7.8 — Chamada da referência de Ferreira e Ribeiro

Adotar a frase completa: “Ferreira e Ribeiro (2018) analisaram módulos de RF em 433 MHz em um sistema de monitoramento residencial, considerando transmissão, potência recebida e alcance da comunicação.” Confirmar no artigo se cada um desses aspectos foi efetivamente analisado; retirar da frase qualquer aspecto não documentado.

### 8.9 — Custo e descarte de equipamentos

Se não houver estudo que quantifique custo ou descarte no contexto analisado, restringir a afirmação: “A integração de dispositivos que ainda funcionam pode evitar sua substituição apenas por falta de compatibilidade com a plataforma de automação.” Acrescentar referência somente se a fonte realmente examinar reaproveitamento, custos ou resíduos; caso contrário, apresentar a frase como motivação técnica do projeto, sem afirmar um efeito geral medido.

### 8.10 — Alternativa do gateway

Depois de “protocolo moderno de interoperabilidade”, citar uma fonte que descreva explicitamente uma ponte Matter para dispositivos externos ao padrão. Candidatos a conferir: `Belli2024`, `Mota2024` e a [documentação oficial da Espressif sobre pontes](https://docs.espressif.com/projects/esp-matter/en/latest/esp32/developing.html). Se a fonte tratar apenas de dispositivos Matter nativos, não usá-la para justificar a ponte.

### 9.3 — Limite de aplicação por segurança

Acrescentar ao fim do parágrafo: “Por manter reproduzíveis os comandos na interface de radiofrequência, o protótipo foi delimitado a aplicações não críticas, nas quais a repetição indevida de um sinal não comprometa o controle de acesso nem outra função que exija proteção elevada.” Ajustar “foi delimitado” para “será delimitado” se os ensaios ainda não tiverem sido definidos.

### 9.6, 9.7, 9.8 e 9.9 — Objetivos específicos

Substituir a lista de sete objetivos por **quatro objetivos verificáveis**. Essa fusão responde à abrangência apontada nos quatro comentários:

1. “Caracterizar, nos dispositivos selecionados para os ensaios, a frequência de operação, a modulação e a estrutura temporal dos comandos de código fixo.” (9.6)
2. “Montar um protótipo com ESP32 e CC1101 capaz de receber e transmitir os comandos caracterizados.” (9.7)
3. “Implementar o cadastro de comandos, sua associação a funções no aplicativo e sua representação em pontos de extremidade Matter pela ponte esp-matter.” (9.8)
4. “Avaliar experimentalmente os fluxos RF→Matter e Matter→RF por taxa de sucesso e latência, segundo procedimentos definidos na metodologia.” (9.9)

Se alguma dessas etapas não for executada, retirar ou ajustar o objetivo correspondente. Descrever na metodologia como serão medidos taxa de sucesso e latência, com quantidade de repetições e pontos de início e fim de cada medição.

## Fundamentação teórica

### 11.8 e 11.10 — Formulações parciais sugeridas pelo professor

Para 11.8, depois de excluir a definição marcada em 11.7, iniciar a seção com: “Por ser um recurso compartilhado, a utilização do espectro de radiofrequência deve seguir regras que favoreçam a coexistência entre serviços e limitem interferências prejudiciais.” Para 11.10, usar: “A faixa em torno de 433 MHz é empregada por dispositivos de baixa potência, como controles remotos, sensores e equipamentos de automação.” Conferir a fonte que sustenta os exemplos.

### 11.6 — Atribuições da Anatel

Ao final da frase que lista atribuição, destinação, condições de uso e homologação, inserir citação **após conferir** quais desses atos sustentam cada parte: `Anatel2017` (Resolução nº 680/2017) e `Anatel2018` (Ato nº 14.448/2017). Se os atos não cobrirem toda a enumeração, separar a frase e citar a norma específica sobre atribuição e homologação.

### 11.9 — Requisitos da faixa

Juntar a frase sobre “requisitos técnicos estabelecidos pela Anatel” à referência normativa do parágrafo seguinte: “No Brasil, a operação desses equipamentos deve atender às condições técnicas aplicáveis aos equipamentos de radiação restrita, incluindo as previstas no Ato nº 14.448/2017 [citação da norma após conferência].” Evitar uma frase sem referência seguida de outra que repete a mesma regra.

### 12.11 — Justificativa para a faixa

Trocar o final do parágrafo por: “A escolha de dispositivos que operam nessa região decorre de sua presença nos equipamentos estudados e da compatibilidade com a interface RF do protótipo. A operação do gateway, por sua vez, deve observar as condições técnicas brasileiras aplicáveis.” Assim, a regulamentação é tratada como requisito de operação, não como motivo único da escolha.

### 12.12 — Frequência de 433,92 MHz e trecho deslocado

Retirar o parágrafo da subseção regulatória. Apresentar o valor nominal do equipamento efetivamente selecionado na seção de materiais ou nos resultados, se ele for relevante e comprovado pela documentação do dispositivo. Levar a explicação sobre desvios de frequência para a discussão das medições, comparando valor nominal e valor observado com as condições do ensaio. Se não houver medição confiável, omitir a comparação.

### 12.13 — Limite de taxa pela largura de banda

Inserir após o parágrafo sobre taxas reduzidas: “Para um canal idealizado com largura de banda (B) e ruído branco gaussiano, o teorema de Shannon–Hartley expressa a capacidade máxima por (C=B\log_2(1+S/N)), em que (S/N) é a relação sinal-ruído linear. A expressão mostra que a capacidade depende tanto da banda disponível quanto da qualidade do sinal; ela não determina, por si só, a taxa útil alcançada por um enlace ASK/OOK real, sujeito a modulação, codificação, interferências e limitações do receptor.” Citar uma fonte de teoria da comunicação. A fórmula e as hipóteses podem ser conferidas nas [notas de comunicação digital do MIT](https://ocw.mit.edu/courses/6-451-principles-of-digital-communication-ii-spring-2005/586348b4c9923d82157938ca47aef270_chap1_3.pdf).

### 12.14 — Potência recebida e equação de Friis

Acrescentar depois da lista de fatores de alcance: “Para um enlace ideal em espaço livre e no campo distante, a potência recebida pode ser estimada por (P_r=P_tG_tG_r(\lambda/4\pi d)^2), em que (P_t) é a potência transmitida, (G_t) e (G_r) são os ganhos das antenas, (\lambda) é o comprimento de onda e (d) é a distância. Obstáculos, reflexões, desalinhamento, interferências e perdas do circuito fazem com que essa estimativa não substitua a medição do enlace real.” Conferir a notação e citar uma fonte de propagação; a [UIT apresenta a formulação em espaço livre](https://www.itu.int/en/ITU-D/Regional-Presence/Africa/Documents/Capacity%20building%20workshop%20on%20SMS4DC/First%20week%20presentations.pdf).

### 13.5 — Ligação do parágrafo sobre dispositivos legados

Mover o parágrafo iniciado por “Outra característica relevante dos dispositivos legados...” para o fim da seção “Interoperabilidade na automação residencial”, imediatamente antes de “Uma possível abordagem para tratar essa incompatibilidade...”. Nesse ponto ele explica a necessidade da ponte. Retirar o parágrafo da seção sobre propriedades do enlace em 433 MHz.

### 13.7 — Nomear as modulações

Usar: “Entre essas técnicas encontram-se as modulações por chaveamento de amplitude (ASK) e por chaveamento liga-desliga (OOK), empregadas em sistemas de radiofrequência de baixa complexidade.” Preservar a citação da frase original apenas se ela sustentar as duas técnicas.

### 13.9 — Fundir ASK e OOK

Criar uma única subseção, “Modulações ASK e OOK”, com dois parágrafos: “Na modulação ASK, símbolos digitais são representados por diferentes amplitudes da portadora. A OOK é um caso particular em que a portadora é alternadamente transmitida e suprimida. Neste trabalho, a distinção importa porque os comandos selecionados precisam ser recebidos e retransmitidos pela interface RF do gateway.” Em seguida, manter uma explicação curta sobre a duração de pulsos e intervalos, diretamente ligada ao método de captura. Remover a descrição histórica e os parágrafos que repetem a simplicidade da técnica. Aplicar junto com os comentários 13.8 e 14.5.

### 14.5 — Informação temporal do sinal OOK

Substituir o parágrafo por: “Após a demodulação OOK, o gateway observa a alternância entre intervalos com portadora e sem portadora. Ele mede a duração desses intervalos e compara a sequência obtida com comandos previamente cadastrados. A interpretação de cada duração depende do dispositivo analisado e deve ser descrita na caracterização experimental.” Isso delimita o que é observado sem pressupor que todo dispositivo utilize o mesmo protocolo.

### 14.6 — Relação entre modulação e código fixo

Condensar em: “A modulação define como o sinal transporta os símbolos; o código fixo descreve o padrão de comando que permanece reproduzível entre acionamentos equivalentes.” Em seguida, passar à explicação da repetibilidade.

### 15.5 — Referência vaga a “solução”

Trocar por: “O uso do gateway proposto para integrar dispositivos de código fixo em funções de controle de acesso deve considerar a possibilidade de captura e repetição dos comandos RF.” A frase identifica o gateway e a interface que continua vulnerável.

### 16.5 — Fonte para código rolante

Ao final do parágrafo sobre algoritmos, quadros e sincronização, conferir se `Ghanem2022` descreve esses aspectos. Se descrever, citá-lo ali; se tratar apenas de ataques de repetição, buscar uma fonte técnica sobre a família específica de código rolante mencionada. Evitar afirmar que todos os sistemas compartilham o mesmo mecanismo.

### 16.6 — Fragmentação da automação residencial

Mover a referência hoje presente no parágrafo seguinte para o fim da afirmação que ela sustenta, **após verificar o conteúdo** de `Belli2024` e `Mota2024`: “...podem empregar protocolos e interfaces incompatíveis entre si [citação].” O parágrafo seguinte pode então explicar como o Matter trata esse problema sem repetir a justificativa.

### 17.10 — Repetição da camada comum

Eliminar “mantendo uma camada de aplicação comum” do segundo parágrafo. Nova redação curta: “Por utilizar IP, o Matter pode operar sobre diferentes tecnologias de conectividade. Essa característica permite separar o modelo de aplicação da tecnologia física empregada pelo dispositivo.” A fonte da afirmação deve permanecer no trecho que introduz Matter.

### 17.11 — Repetição da interoperabilidade no modelo de dados

Retirar a frase final “reduzindo a necessidade de interfaces proprietárias específicas para cada equipamento”. Manter apenas a consequência necessária à subseção: “Controladores compatíveis interpretam atributos, comandos e eventos expostos nos pontos de extremidade segundo o modelo de dados do Matter.”

### 17.12 — Tecnologias de rede do Matter

Inserir ao fim da frase sobre IPv6, Wi-Fi, Ethernet e Thread uma referência oficial da Connectivity Standards Alliance ou documentação técnica do protocolo que enumere esses transportes. Conferir a edição usada e manter a explicação de BLE separada, como comissionamento, para não confundi-la com o transporte IP de operação.

### 18.8 — O que a ponte representa

Substituir o trecho marcado por: “O gateway é o nó Matter conectado à rede. Cada dispositivo RF cadastrado permanece fora dessa rede e é apresentado pelo gateway por meio de um ponto de extremidade com o tipo de dispositivo e os clusters adequados à função cadastrada.” Usar “é apresentado” no plano arquitetural; só declarar que o protótipo já realiza isso após a demonstração.

### 18.9 e 19.1 — Referências sobre esp-matter

Para a descrição de APIs, exemplos e suporte a ponte, usar a [documentação oficial do esp-matter](https://docs.espressif.com/projects/esp-matter/en/latest/esp32/introduction.html) e a [seção de desenvolvimento da Espressif](https://docs.espressif.com/projects/esp-matter/en/latest/esp32/developing.html), conforme a função exata afirmada. Registrar as fontes em `referencias.bib` com título, organização, versão e data de acesso; não criar citação textual “ESPRESSIF SYSTEMS, 2026” sem entrada bibliográfica correspondente.

### 19.2 — Motivo da escolha do ESP32

Substituir a justificativa genérica por: “A disponibilidade de documentação, exemplos e ferramentas oficiais para esp-matter facilitou o planejamento da implementação e motivou a escolha do ESP32 para o protótipo.” O texto apresenta uma decisão do projeto sem alegar superioridade universal da plataforma.

## Metodologia, arquitetura e resultados

### 20.2 — Fluxograma do desenvolvimento

Inserir um fluxograma após o primeiro parágrafo da metodologia com as etapas: **requisitos → seleção de ESP32/CC1101 → caracterização do dispositivo RF → implementação da recepção/transmissão → cadastro e mapeamento → ponte Matter → integração → ensaios RF→Matter e Matter→RF → análise de taxa de sucesso e latência**. Referir-se à figura no texto e identificar “Fonte: elaborado pelo autor”. Mostrar somente etapas realmente executadas na versão final.

### 20.4 — Escolha de termo para a arquitetura

Entre as duas opções oferecidas pelo professor, usar **“arquitetura adotada”** na metodologia, pois essa seção descreve decisões de projeto. Reservar “arquitetura proposta” para passagens que ainda apresentem a concepção antes de sua implementação.

### 21.1 — Justificativa técnica dos componentes

Trocar a frase riscada por: “Os requisitos de conectividade IP, comunicação SPI com o transceptor e operação bidirecional em 433 MHz orientaram a seleção do ESP32 e do CC1101.” A tabela deve ligar cada requisito a uma capacidade verificável do componente; não usar a frase “decisões arbitrárias de projeto”.

### 21.2 — Tabela de requisitos ausente

Criar a tabela anunciada, com colunas **requisito**, **necessidade no gateway**, **componente/capacidade** e **evidência**. Linhas mínimas: comunicação IP/Matter → ESP32 com Wi-Fi e suporte esp-matter; comunicação com rádio → SPI do ESP32 e CC1101; recepção e transmissão em 433 MHz → CC1101; ASK/OOK → modo configurável do CC1101; captura temporal → saída digital do sinal demodulado. Confirmar cada capacidade no manual oficial do modelo usado e substituir “Tabela X” por `\ref{...}`. Se não for possível sustentar a tabela, retirar a chamada e explicar os critérios em prosa.

### 21.3 — Título da seção de componentes

Adotar a sugestão do professor com uma pequena delimitação: **“Especificações técnicas dos componentes do gateway”**. Esse título cobre as subseções ESP32 e CC1101 sem sugerir que serão descritos todos os dispositivos usados nos ensaios.

### 21.4 e 22.1 — Justificativas repetidas do ESP32

Manter um único parágrafo após a especificação do módulo: “A escolha do ESP32 reuniu conectividade Wi-Fi para a rede IP, interface SPI para controlar o CC1101 e suporte documental ao esp-matter. Esses recursos atendem aos requisitos de comunicação e desenvolvimento definidos para o protótipo.” Excluir o parágrafo que começa por “A disponibilidade de documentação, kits de desenvolvimento...” e a reapresentação extensa do suporte Espressif já explicada no capítulo 2. Usar fontes verificadas para as capacidades técnicas.

### 22.2 — Bluetooth sem função demonstrada

Retirar o parágrafo sobre Bluetooth da justificativa do microcontrolador, já que a metodologia não descreve uso desse recurso no fluxo do gateway. Se o comissionamento BLE for efetivamente parte do protótipo, acrescentar um procedimento verificável na seção de implementação e citá-lo aqui; a mera presença do rádio no módulo não justifica o parágrafo.

### 22.3 — Terminologia do CC1101

Padronizar **“transceptor CC1101”** em títulos e texto, pois o componente realiza recepção e transmissão. Corrigir eventual ocorrência de “transponder” que se refira ao CC1101; manter “transponder” apenas se designar outro equipamento com função própria.

### 23.1 — Alternativa de módulos OOK

Excluir o parágrafo completo iniciado por “Durante a concepção do protótipo também poderiam ser utilizados módulos...”. A informação necessária já cabe no início da subseção CC1101: “Como o gateway precisa receber e transmitir, foi selecionado um transceptor configurável que reúne os dois modos de operação.”

### 23.2 — Instrumentos na seção de resultados

Remover a seção 3.3 e suas subseções da metodologia. Na metodologia, manter apenas a identificação do dispositivo RF de teste e os critérios de seleção, em parágrafo breve. Criar, no capítulo de resultados, uma subseção “Configuração dos ensaios” que informe modelo do analisador, antenas, distância, parâmetros do instrumento e condições de medição; apresentar espectros e valores observados em “Resultados de radiofrequência”. Eliminar “escrever mais tarde” e referências a tabelas ou figuras ainda inexistentes.

### 24.1 — Decisão sobre o dispositivo de teste

Na versão final, substituir a hipótese sobre o PPA por uma declaração factual preenchida após verificação: “Os ensaios de validação utilizaram [modelo], cuja operação com código fixo foi confirmada por [procedimento/documentação]. O PPA Zap Pop 2 [foi apenas instrumento preliminar/foi usado nos ensaios finais], conforme [evidência].” Se a decisão ainda estiver pendente, não apresentar o dispositivo como amostra validada.

### 24.2 — Comentário truncado

O comentário não permite identificar uma redação pretendida; a marcação e o comentário 24.3 apontam para o mesmo parágrafo. Resolver ambos retirando “Essa distinção é necessária...” inteiro. A distinção entre dispositivo preliminar e dispositivo final, se relevante, deve constar de uma frase factual no relato dos ensaios, como em 24.1.

### 24.4 — Critérios sem lista de tópicos

Converter a enumeração em prosa: “O dispositivo selecionado para os ensaios deve operar na região de 433 MHz, utilizar modulação compatível com o CC1101 e apresentar comandos de código fixo reproduzíveis. A validação requer ainda um receptor ou atuador que permita verificar fisicamente a execução do comando e informação técnica suficiente para caracterizar o sinal.” Na monografia final, trocar “deve” por uma descrição do equipamento efetivamente escolhido e documentar como cada critério foi verificado.

### 25.1 — Dados preliminares na metodologia

Mover o valor de 433,968 MHz, a captura do analisador e a interpretação da potência para a seção de resultados de RF. Na metodologia, deixar somente o procedimento: instrumento, configuração, distância, antenas, número de capturas e forma de registro. Na seção de resultados, identificar a medição como **preliminar** caso o PPA não seja o dispositivo usado na validação final. Não substituir uma potência medida no ponto de observação por “potência transmitida”.

### 26.1 — Responsabilidade do gateway

Trocar por: “O gateway interpreta os comandos do dispositivo legado e os relaciona às funções expostas no Matter. O dispositivo RF mantém sua operação original, enquanto o controlador Matter interage apenas com a representação fornecida pela ponte.”

### 26.2 e 26.3 — Apresentação da figura

Excluir a frase iniciada por “A inclusão da Figura X tem como objetivo demonstrar...”, inclusive a pequena marcação 26.3, cujo comentário “a” não esclarece uma correção autônoma. Após inserir a figura real, usar: “A Figura [número] mostra os componentes do gateway e os caminhos de comunicação RF→Matter e Matter→RF.” A frase deve apontar para uma figura existente e não repetir sua finalidade em termos abstratos.

### 26.4 — Domínio RF repetido

Eliminar o primeiro parágrafo da subseção “Domínio de radiofrequência”. Iniciar diretamente pela interface: “O CC1101 recebe e transmite os sinais dos dispositivos de código fixo cadastrados, sob controle do ESP32.” O escopo em 433 MHz, ASK/OOK e código fixo já foi fixado na introdução e nos requisitos.

### 26.5 — Recepção e transmissão pelo CC1101

Substituir o parágrafo por duas frases separadas: “Na recepção, o CC1101 demodula o sinal RF e entrega ao ESP32 uma sequência digital; o firmware registra seus intervalos e a compara com comandos cadastrados. Na transmissão, o ESP32 recupera a sequência associada à função solicitada e controla o CC1101 para emitir o sinal correspondente.” Ajustar “registra seus intervalos” à implementação real do firmware; não afirmar que o transceptor sozinho identifica o comando.

### 27.1 — Elementos do cadastro sem tópicos

Trocar a lista por: “Cada cadastro reúne uma identificação interna do dispositivo, a representação do comando RF e a função lógica atribuída pelo usuário. A função é vinculada ao ponto de extremidade e à operação Matter correspondentes.” Se o armazenamento efetivo usar outra estrutura, descrever a estrutura implementada, mantendo a separação entre sinal capturado e significado atribuído.

### 28.6 — Figuras de funcionamento

Planejar **três figuras funcionais**, cada uma referida e explicada no texto: (1) arquitetura com dispositivo RF, CC1101, ESP32, aplicativo e controlador Matter; (2) fluxo RF→Matter; (3) fluxo Matter→RF. Na primeira, mostrar o aplicativo ligado ao gateway apenas para configuração. Nas duas últimas, mostrar decisão de correspondência, função associada e saída; indicar falha ou comando não cadastrado quando isso for tratado na implementação. Condensar as listas dos fluxos após inserir as figuras.

### 28.8 — Repetição da documentação da plataforma

Excluir a frase que começa por “A documentação da plataforma prevê a criação de pontos de extremidade...”. O parágrafo anterior já atribui ao esp-matter o modelo de dados. Preservar aqui apenas o que o protótipo faz ou fará: “No gateway, os dispositivos cadastrados são associados a pontos de extremidade da ponte conforme suas funções.” Citar documentação na seção de plataforma, não repetir a descrição.

### 29.1 — Fluxo RF→Matter

Usar um fluxograma com: **acionamento RF → recepção/demodulação no CC1101 → captura no ESP32 → comando cadastrado? → (não: registrar/ignorar; sim: localizar dispositivo e função) → atualizar atributo ou gerar evento Matter → disponibilizar ao controlador**. No texto, substituir a lista por duas ou três frases que expliquem o critério de correspondência e o resultado observado; a decisão “registrar/ignorar” deve refletir o comportamento real do firmware.

### 29.2 — O que o ecossistema recebe

Complementar a frase com: “Por exemplo, quando o comando RF cadastrado como ‘ligar’ é reconhecido, o gateway atualiza a representação da função correspondente no ponto de extremidade Matter, permitindo que um controlador compatível observe o novo estado lógico.” Deixar claro que essa atualização **não comprova, por si só, o estado físico do atuador**, conforme a subseção de gerenciamento de estado.

### 29.3 — Fluxo Matter→RF

Usar um fluxograma com: **comando do controlador Matter → identificação do ponto de extremidade e da função → comando RF associado existe? → (não: informar falha; sim: recuperar sequência) → configurar CC1101 em transmissão → emitir sinal → verificar resposta física no ensaio**. Distinguir a emissão do sinal da confirmação de execução pelo receptor legado; usar no texto apenas os passos que a implementação realmente disponibiliza.

### 31.1 — Avaliação já realizada na versão final

Na metodologia, formular o critério antes do ensaio: “A avaliação distingue a emissão correta do comando pelo gateway da execução física pelo equipamento legado.” Nos resultados, substituir por fatos: “Em [N] tentativas, o gateway transmitiu corretamente em [X]; a ação física foi confirmada em [Y].” Se não houver observação física, declarar a limitação em vez de inferir sucesso a partir da transmissão.

### 31.2 — Limite de segurança em frase direta

Substituir o parágrafo por: “O gateway integra os dispositivos ao Matter, mas não protege o enlace RF legado contra a captura e a repetição de comandos de código fixo.” A explicação dos mecanismos de segurança de Matter pode permanecer no parágrafo anterior.

### 31.3 e 31.4 — Código rolante e trabalho futuro repetidos

Excluir o parágrafo iniciado por “Protocolos que empregam código rolante...” da subseção de limites de segurança: o tema já foi explicado na fundamentação. Substituir o último parágrafo por uma única frase de encaminhamento, se necessária: “A integração de dispositivos de código rolante é tratada como possibilidade de trabalho futuro.” Na conclusão, retomar essa possibilidade uma única vez, condicionada aos resultados e às limitações observadas.

## Fontes técnicas conferidas para estas sugestões

- [MIT OpenCourseWare, capacidade de canal AWGN e relação entre banda e sinal-ruído](https://ocw.mit.edu/courses/6-451-principles-of-digital-communication-ii-spring-2005/586348b4c9923d82157938ca47aef270_chap1_3.pdf).
- [UIT, equação de Friis e perdas em espaço livre](https://www.itu.int/en/ITU-D/Regional-Presence/Africa/Documents/Capacity%20building%20workshop%20on%20SMS4DC/First%20week%20presentations.pdf).
- [Espressif, introdução ao esp-matter](https://docs.espressif.com/projects/esp-matter/en/latest/esp32/introduction.html) e [desenvolvimento com a plataforma](https://docs.espressif.com/projects/esp-matter/en/latest/esp32/developing.html).

Essas páginas fundamentam apenas os pontos técnicos identificados acima. As demais referências mencionadas pelo nome de chave bibliográfica são candidatas a conferir no texto integral antes de uso.
