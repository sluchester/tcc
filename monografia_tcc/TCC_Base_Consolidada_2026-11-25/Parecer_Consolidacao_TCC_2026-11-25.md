# Verificação e consolidação das evidências de implementação

**Projeto:** TCC — Gateway RF→Matter, Luan de Barros Conceição.  
**Data documental:** 25/11/2026.  
**Entrada:** `TCC_Coleta_Implementacao_2026-11-25.zip`.  
**Finalidade:** conferir a coleta local, atualizar a base da cronologia e indicar o conteúdo sustentado para metodologia, desenvolvimento e implementação.

## 1. Parecer sobre o material recebido

O pacote recupera os principais fontes e configurações necessários para explicar tecnicamente a implementação funcional. A leitura dos códigos é consistente com o fluxo de recepção RF, reconhecimento de dois códigos, cadastro em NVS e solicitação de comandos Matter ao alvo com LED. Foram confirmadas a construção explícita de `CommandPathParams`, a inicialização do adaptador após Matter, a preservação do manifesto no preparador do alvo e a separação entre firmware funcional e instrumentação posterior.

As novas evidências fortalecem partes antes apoiadas somente no relato: existe um resumo visual de 1000 operações SPI sem falhas, há quatro registros de passagem pela rotina de atuação do alvo e uma sessão datada do configurador com aprendizagem de B e interação real com o gateway. Elas não equivalem a uma demonstração completa de todas as funcionalidades, nem recuperam as mensagens antigas que não constam do acervo.

**A base já permite aprofundar a redação da metodologia e do desenvolvimento.** As lacunas restantes devem ser explicitadas nas afirmações que dependem delas, sem impedir a documentação dos subsistemas cujos fontes e registros estão disponíveis.

## 2. O que foi conferido nesta revisão

O ZIP possui 269 entradas de arquivo, totalizando 7.781.889 bytes descomprimidos. Seu teste de integridade CRC não identificou falhas. O SHA256 do ZIP recebido é:

```text
81460142b28d9880d1b1643ea6e6eebd9f3c4f03c1d56af3583ea90a48b91fdc
```

Foi recalculado o hash das 268 entradas cobertas por `Manifesto_SHA256.csv`, sem divergências de tamanho ou SHA256. As 225 cópias relacionadas em `Inventario_Arquivos.csv` também coincidem com seus hashes de cópia. Quinze delas são declaradas como redigidas para compartilhamento. A coerência dos campos de igualdade/diferença das 50 comparações foi conferida: 42 pares iguais e oito diferentes, conforme os hashes registrados.

Os 225 itens são o subconjunto de originais selecionados pela coleta; o manifesto cobre também os relatórios e índices gerados. Portanto, 225 e 268 descrevem conjuntos diferentes e não são contagens conflitantes.

**Limite da conferência:** nesta sessão foram examinados os bytes do pacote recebido, os logs originais anteriormente anexados e os códigos disponíveis. O computador do autor não foi acessado. A preservação dos originais e a igualdade dos estados Git antes/depois são resultados registrados pela coleta local, não verificações repetidas aqui sobre aquele computador. Os ELF e BIN não estão no ZIP; seus hashes completos estão nos metadados da coleta. Não foram executados scripts recebidos, compiladores, instaladores ou operações em dispositivos.

Os anexos `Verificacao_Independente_Coleta.json`, `Eventos_Conferidos.csv` e `Correlacao_L4_N1_Conferida.csv` registram o resultado desta análise. Os caminhos e linhas seguintes referem-se aos arquivos preservados no pacote, cuja estrutura foi mantida na base consolidada.

## 3. Resultados novos e seu alcance

A Tabela 1 liga cada nova conclusão ao registro e à interpretação adequada. Sua finalidade é orientar a redação, diferenciando configuração de código, registro de execução e observação física.

**Tabela 1 — Evidências adicionais conferidas.**

| Tema | Evidência examinada | Conclusão sustentada | Limite |
|---|---|---|---|
| SPI | N4, captura `figura1-confirmacao-comunicacao-spi-cc1101.png` | A saída visível registra PARTNUM 0x00, VERSION 0x14 e `SPI_TEST,attempts=1000,failures=0` | Somente dez readbacks individuais aparecem; a imagem não contém hash do firmware |
| Clock do diagnóstico | `fontes/diagnosticos_spi_rf/01_spi/src/main.cpp`, linhas 14 e 29 | A revisão local configura SPI em 100.000 Hz | A captura visual é compatível com o programa, sem provar a identidade integral do firmware executado |
| Clock da integração | `fontes/gateway_funcional/main/rf_adapter.cpp`, linha 67 | O adaptador nativo configura SPI em 1.000.000 Hz | Não extrapolar o resumo do teste de 100 kHz para um ensaio equivalente de 1000 operações a 1 MHz |
| Alvo | N3, linhas 403, 429, 459 e 485 | A rotina do alvo registrou On, Off, On, Off após chamadas ao GPIO21 | Não é medição elétrica/óptica independente nem registro de quatro pressões RF |
| Origem das quatro atuações | N3, requests nas linhas 398, 426, 454 e 482 | O remetente é 0x1B669, o commissioner | Não atribuir esses quatro eventos ao gateway 0x7283 |
| Configurador | N2, linhas 404–449; logger de `configurador.py` | Sessão datada compatível com o configurador, aprendizagem de B confirmada, leitura posterior e solicitações On/Off | Aprendizagem de A tem registro truncado; a tela e todos os fluxos da GUI não foram capturados |
| Recadastro | N1, linhas 1632 e 1643 | Existem confirmações `LEARN_SAVED` de A e B | Não fecha a sequência completa de persistência após exclusão/reinicialização |
| Sobreposição de logs | Tuplas exchange/sessão/message ID de L4 e N1 | Os 46 requests de L4 reaparecem em N1 | Não somar como 46 novas tentativas |
| Revisão funcional | `rf_adapter.cpp`, linha 102; `app_main.cpp`, linha 203 | A correção de API e a inicialização RF constam do fonte recuperado | Fonte atual não é um snapshot integral certificado do instante da compilação |
| Instrumentação | Pasta de métricas separada e ausência de hooks na V2 | A revisão recuperada do gateway não integra a instrumentação posterior | Não conclui que ela nunca tenha sido aplicada em outro momento; não há execução física confirmada |

Fonte: conferência dos arquivos do pacote, visualização de N4 e comparação com L1–L4 já disponíveis no chat. N1–N4 mantêm os identificadores definidos no relatório da coleta.

### 3.1. SPI: agora existe um resultado registrado

A captura visual mostra o envio de firmware pelo PlatformIO, a abertura do monitor em 115200 baud, identidade do rádio, dez operações alternando escrita/leitura de 0x5A e 0xA5 e o resumo de 1000 tentativas sem falhas. Esse registro permite substituir a antiga lacuna “não existe saída recuperada do teste SPI” por uma descrição específica do resultado visível.

O teste exercita o registrador ADDR 0x09. Sua importância metodológica é verificar o caminho digital entre ESP32 e CC1101 antes da interpretação dos pulsos do controle. O resultado não caracteriza perda de quadros no ar, sensibilidade do receptor ou latência Matter.

O relógio da captura mostra “3 de nov 15:39”, sem ano ou fuso. O inventário informa mtime em 2026, mas os dois elementos não devem ser fundidos em uma data de ensaio certificada. Pode-se apresentar a data completa como não recuperada, preservando o dia/mês/hora visíveis.

### 3.2. Alvo: registro de aplicação e origem do comando

O fonte recuperado do alvo configura GPIO21 e registra `ACTUATE` logo depois da chamada `gpio_set_level`. N3 contém quatro registros desse tipo. Os requests associados utilizam os comandos 0x01 e 0x00 no cluster 0x0006, e não o comando Toggle 0x02.

Algumas mensagens internas do cluster usam a palavra `Toggle` ao descrever a atualização de estado. Esse texto genérico do log não muda o identificador do comando recebido. Na monografia, os IDs e o caminho do código devem orientar a interpretação: o sistema solicita On/Off.

Os quatro registros pertencem a comandos diretos do commissioner. Eles fortalecem a verificação isolada do alvo antes da interpretação do fluxo integrado, sem se tornarem evidência de atuação física para cada pressão RF. O código não verifica o retorno de `gpio_set_level` nesses trechos, e o log não mede eletricamente o pino ou opticamente o LED. A observação visual relatada pelo autor continua sendo uma categoria de evidência própria.

### 3.3. Configurador: a lacuna deve ser reduzida, não mantida integralmente

N2 contém 532 linhas com timestamps de computador em UTC−03:00, entre 18/11/2026 às 20h28min26s e 20h35min16s. O formato de timestamp e o marcador `[COMPUTADOR → ESP32]` correspondem ao logger do fonte `configurador.py` recuperado.

Na sequência de B, o pedido `learn b` aparece na linha 411, a pressão reconhecida na 416 e `LEARN_SAVED,b,14363810` na 417. A consulta subsequente, linhas 418–422, recupera A/B. A inspeção de `rf_adapter.cpp` mostra que `LEARN_SAVED` é emitido depois de `nvs_commit`; a inspeção de `protocolo.py` mostra que o configurador solicita a leitura posterior antes de concluir seu estado de confirmação. As evidências são coerentes entre firmware, protocolo e captura.

Assim, já é possível relatar uma sessão documentada de uso do configurador com o dispositivo. A afirmação anterior de ausência total de evidência física da interface ficou desatualizada. Permanece sem demonstração completa a experiência visual da GUI, a confirmação íntegra de A nessa sessão, a exclusão pela interface e todos os caminhos de erro. O registro não permite afirmar que cada widget e cada mensagem visual foram validados.

### 3.4. Cadastro: o que foi recuperado e o que falta

N1 preserva o comando `clear`, um trecho posterior de boot e as confirmações de aprendizagem de A e B. A sequência é consistente com a exclusão e o recadastro informados pelo autor. O próprio fonte registra zero em ambos os slots ao limpar, faz commit e usa os valores lidos da NVS no próximo início.

Faltam, porém, consultas com zeros antes e depois da reinicialização, associadas à tentativa sem atuação. Também não foi recuperada uma aprendizagem com código diferente dos defaults compilados. Portanto, escrever “o mecanismo persistente está implementado e o recadastro foi registrado” é mais preciso que declarar demonstrada a sequência completa de persistência em todas essas condições.

## 4. Identificação das revisões e responsabilidade dos códigos

Os metadados B1 registram hashes completos de ELF que coincidem com os identificadores de ELF declarados nos respectivos BIN. A coleta local informa que comparou os arquivos diretamente. Nesta revisão, foi conferida a igualdade desses campos nos metadados e a compatibilidade com os prefixos de hash nos logs originais L2/L3/L4.

**Tabela 2 — Identificadores de aplicação recuperados pela coleta local.**

| Projeto | SHA256 de ELF reportado | Compilação declarada |
|---|---|---|
| `light_switch` | a4304e382e446e57770e43b4a3cb980f81edfa6c0192a4a169030d1f1532ba9c | 12/11/2026, 14:52:38 |
| `rf_target_led` | cded949ea153d944ce22f5f32c0c478f67ae748d4d7771770053c68bf5fcb6e2 | 17/11/2026, 17:15:35 |
| `rf_matter_switch` | 2ea24693d95d0a29d635d6e15b052dcf1bd02249399a29bc09cedd1f818d46ab | 17/11/2026, 22:32:43 |

Fonte: `referencias_sdk/Artefatos_Build.json`, cotejado com os prefixos de aplicação dos logs anteriores. Os arquivos ELF/BIN foram deliberadamente omitidos da entrega, e não foram recalculados nesta sessão. Os horários de compilação não têm fuso declarado.

Os três projetos herdam `project_name=light_switch`. Esse nome não distingue suas funcionalidades; os identificadores de aplicação e os registros de execução fornecem uma associação mais específica. Não é necessário renomear ou recompilar nada para realizar a documentação.

Os rótulos V0–V4 são categorias documentais: diagnósticos, Matter sem RF, RF→Matter, configurador e instrumentação. A “revisão documental 3” entregue aqui é outra classificação; não significa uma nova versão do firmware ou a GUI V3.

A separação da autoria deve ficar clara na implementação:

- o diagnóstico SPI, a integração do rádio, o parser/filtro, o perfil gerado, o cadastro e o configurador compõem a implementação desenvolvida para o projeto;
- o driver do exemplo `light_switch` é reaproveitado da Espressif; o pacote registra sua igualdade com a referência;
- os serviços de Matter, binding, sessões, NVS e GPIO utilizam APIs e componentes do SDK, que devem manter a atribuição de origem;
- as bibliotecas Arduino pertencem à caracterização inicial; o adaptador integrado é nativo de ESP-IDF.

A correspondência dos artefatos com os logs não certifica todos os bytes dos fontes no instante de compilação. Também não certifica o firmware atualmente residente nas placas, cuja flash não foi lida. Esses limites não invalidam o uso dos fontes recuperados para explicar a implementação, desde que sua condição de revisão recuperada seja declarada.

## 5. Encadeamento técnico confirmado nos fontes

O código recuperado permite detalhar a integração sem depender apenas da descrição do comportamento externo. A Tabela 3 organiza os pontos essenciais e suas localizações.

**Tabela 3 — Caminho da entrada RF à solicitação Matter.**

| Etapa | Arquivo e localização | Função |
|---|---|---|
| Início do adaptador | `fontes/gateway_funcional/main/app_main.cpp:201–203` | Inicia Matter, verifica o resultado e chama `rf_adapter_start()` |
| Inicialização do rádio | `main/rf_adapter.cpp:61–85` | SPI2, reset, identidade, perfil, calibração e RX |
| Captura das bordas | `main/rf_adapter.cpp:86–96` | Mede intervalos e enfileira a transição com sequência |
| Estruturas de execução | `main/rf_adapter.cpp:167–177` | Fila de 512 bordas, oito controles e tarefa dedicada |
| Parser e filtro | `main/ev1527.hpp` | Reconstrói 24 bits, valida tempos e controla repetição/rearme |
| Associação e NVS | `main/rf_adapter.cpp:124–164` | Lê A/B, aprende, limpa e seleciona a função |
| Solicitação local | `main/rf_adapter.cpp:97–108` | Constrói o caminho e chama `client::cluster_update` |
| Binding do SDK | `referencias_sdk/esp-matter/components/esp_matter/esp_matter_client.cpp:116–175` | Ajusta o destino pelo vínculo e notifica o cliente |
| Envio do invoke | `fontes/gateway_funcional/main/app_driver.cpp:239–274` | Usa payload vazio OnOff e solicita a interação |
| Resultado da aplicação | `main/app_driver.cpp:228–237` e logs DMG | Registra callbacks; os logs de resposta fornecem o status do servidor |

Fonte: inspeção dos arquivos recebidos. Os caminhos abreviados `main/` na tabela referem-se a `fontes/gateway_funcional/main/`.

O adaptador usa dois quadros iguais próximos e rearme após silêncio de 300 ms; descarta bordas com idade superior a 500 ms e reinicia a análise quando detecta lacuna sequencial. Esses parâmetros são do algoritmo recuperado. Não medem diretamente taxas de perda na interface aérea.

O cliente solicita On para A e Off para B. Ele não consulta o estado remoto para decidir se deve suprimir a ação. O mesmo estado visual após novas pressões é coerente com comandos que definem estados. O filtro de mensagens repetidas de uma pressão é um mecanismo distinto da semântica On/Off.

## 6. Como incorporar à monografia atual

O PDF `monografia(1).pdf` continua disponível no acervo desta conversa e foi examinado na revisão de 24/11. A ausência desse PDF nas pastas do computador examinadas pelo Codex não significa que ele esteja ausente do projeto documental. A coleta local não alterou nem analisou novamente esse arquivo.

A Tabela 4 indica as mudanças de conteúdo recomendadas. Seu objetivo é transformar a recuperação documental em explicação acadêmica, sem transportar todo o terminal para o capítulo.

**Tabela 4 — Atualizações sustentadas pelas novas evidências.**

| Local do TCC | Atualização recomendada |
|---|---|
| 3. Metodologia | Explicar verificação incremental e distinguir fonte, log de execução e observação do LED |
| 4.1. Montagem e verificação | Acrescentar algoritmo do diagnóstico SPI, resumo visual 1000/0 e distinção entre clock de bancada e integrado |
| 4.2. Recepção e filtro | Apresentar perfil de 24 bits, valores A/B, caminho ISR/fila/tarefa, parser e limites de rearme |
| 4.3. Cadastro persistente | Descrever namespace/chaves, commit, defaults, clear com zeros e recadastro registrado; manter lacuna da sequência completa de persistência |
| Subsection de configurador USB | Substituir “sem evidência física” por “sessão de uso documentada, com validação parcial” e explicar confirmação/leitura posterior |
| 4.4. Matter | Apresentar ACL e binding verificados, origem do driver e distinção entre commissioner e gateway |
| 4.5. Integração | Referenciar o código efetivo e os status de aplicação; separar aceitação local, resposta Matter e atuação do alvo |
| 5. Resultados | Acrescentar SPI e quatro ACTUATE como verificações isoladas, sem incorporá-los às 150 tentativas por distância |
| Apêndices | Preservar hashes, revisões, trechos essenciais de código, logs e a matriz de rastreabilidade |

Fonte: estrutura da monografia atual e evidências conferidas do pacote. A implementação deve continuar descrita como gateway de comandos RF→Matter, sem afirmar Bridge formal, transmissão Matter→RF ou classificação automática de protocolos.

### 6.1. Parágrafo sugerido — verificação SPI

> A comunicação digital entre o microcontrolador e o transceptor foi verificada por um programa de diagnóstico independente das bibliotecas de recepção RF. O procedimento alterna valores 0x5A e 0xA5 no registrador ADDR e compara a leitura subsequente com o valor escrito. A captura de tela preservada registra a identificação do rádio e um resumo de 1000 tentativas sem falhas, além das dez primeiras comparações individuais. O fonte local recuperado utiliza SPI em modo 0 a 100 kHz; o adaptador nativo integrado posteriormente configura o barramento em 1 MHz. Essa verificação sustenta o funcionamento observado da interface digital, sem constituir medida de recepção RF ou de desempenho da comunicação Matter.

Inserir em 4.1, citando N4 e o fonte como material autoral. A data completa do ensaio permanece não certificada. A imagem pode ser usada em apêndice ou como figura, com legenda que explique o que está sendo comprovado.

### 6.2. Parágrafo sugerido — atuação do alvo

> O alvo de bancada implementa um endpoint OnOff cujo callback aplica o valor solicitado ao GPIO21. Foram recuperados quatro registros `ACTUATE`, na sequência On, Off, On e Off, associados a solicitações diretas do commissioner. Esses registros documentam a passagem pela rotina de aplicação do alvo e complementam a verificação isolada da comunicação Matter. A saída de software não foi tratada como medição elétrica ou óptica do LED e não foi associada retroativamente a cada tentativa da etapa RF→Matter.

Inserir no desenvolvimento do alvo e referenciar N3 em resultados. As observações visuais do LED relatadas pelo autor devem continuar identificadas separadamente.

### 6.3. Parágrafo sugerido — configurador e cadastro

> O configurador USB utiliza comandos textuais do console para consultar e alterar os dois códigos armazenados pelo gateway. A conclusão de uma aprendizagem depende do registro `LEARN_SAVED` e de consulta posterior, evitando interpretar a resposta genérica do console como confirmação de gravação. Uma sessão preservada de 18/11/2026 documenta a aprendizagem de B, a recuperação dos códigos cadastrados e solicitações On e Off com respostas Matter. A captura demonstra uso parcial do configurador com o dispositivo; a aprendizagem de A nessa sessão possui registro truncado, e a validação completa das telas e da exclusão pela interface não está documentada.

Inserir na subseção de configuração local, citando N2 e os módulos de protocolo/transporte. Essa formulação substitui a afirmação anterior de ausência total de evidência de uso com hardware.

## 7. Lacunas que permanecem e prioridade de uso

A ausência de uma captura RX completa impede caracterizar sua distribuição temporal de maneira retrospectiva. A falta de registros individuais das 150 tentativas impede associar cada uma delas a um request ou a uma linha do alvo; as contagens agregadas informadas pelo autor devem permanecer com essa origem declarada.

A cronologia já relaciona 52 marcos recuperáveis, mas não é uma exportação integral de todas as conversas desde 30/10. As datas ausentes e o primeiro teste isolado da placa não foram reconstruídos por hipótese. Fotografia da montagem e identificação física do módulo ainda são úteis para fechar a reprodução das ligações.

A instrumentação posterior não está na revisão recuperada do gateway. O instalador ainda procura `SRC_DIRS "."`, enquanto o CMake do projeto usa `${SRC_DIRS_LIST}`. Esse ponto é documentado como limitação do ramo de métricas, sem alterar o código ou expandir a avaliação funcional para desempenho não medido.

O próximo passo de redação pode usar a base consolidada para aprofundar o capítulo de desenvolvimento, mantendo essas limitações junto às afirmações correspondentes. Não é necessário recuperar cada mensagem ausente para explicar o funcionamento técnico já sustentado pelos fontes e registros.

## 8. Arquivos consolidados e preservação

O pacote consolidado preserva os 269 arquivos recebidos e acrescenta este parecer, a cronologia em revisão documental 3, a matriz de rastreabilidade e os resultados de conferência. O manifesto original continua descrevendo os arquivos originais da coleta; o novo `Manifesto_Consolidado_SHA256.csv` cobre também os acréscimos, exceto ele próprio.

O ZIP recebido não foi alterado, e nenhum fonte recuperado foi corrigido nesta análise. Os parágrafos sugeridos descrevem os dados existentes e não introduzem novos ensaios. A revisão documental 3 deve ser lida em conjunto com os arquivos de referência que ela aponta, preservados no pacote consolidado.
