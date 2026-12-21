# Cronologia técnica do desenvolvimento — Gateway RF→Matter

**Autor do projeto:** Luan de Barros Conceição.  
**Data desta reconstrução:** 24/11/2026.  
**Recorte solicitado:** desenvolvimento iniciado em 30/10, até o estado documentado em 24/11/2026.  
**Versão:** 1, documental e rastreável; pendente de complementação pelo histórico integral e pelos fontes efetivamente gravados.

## 1. Finalidade, materiais e regra de leitura

Este dossiê organiza a evolução do protótipo para subsidiar os capítulos de metodologia, desenvolvimento e implementação. Cada marco relaciona necessidade, decisão técnica, código, verificação e contribuição para o resultado integrado. A ordem representa uma reconstrução retrospectiva, e não um planejamento de etapas futuras.

Foram examinados o PDF `monografia(1).pdf`, os quatro novos logs, os códigos iniciais preservados, o perfil RF gerado, os módulos do configurador USB, os registros de validação das entregas e o histórico disponível nesta conversa. O PDF atual contém 24 páginas físicas, incluindo elementos pré-textuais; a numeração impressa termina em 23. Ele foi adotado como referência textual atual, sem modificar o arquivo.

**Não é possível certificar uma relação de todas as mensagens desde 30/10 com o material disponível.** A recuperação adicional de conversas anteriores não ficou disponível nesta sessão. Assim, o documento registra todas as interações e os marcos recuperáveis nos materiais examinados, identifica lacunas e oferece instruções para o Codex coletar os arquivos faltantes. Datas ausentes não foram preenchidas por suposição.

Empregam-se quatro categorias de evidência, explicitadas ao longo do texto:

| Categoria | Significado | Uso permitido |
|---|---|---|
| Registro direto | Conteúdo de log ou arquivo identificado e examinável | Descrever o evento registrado e seu alcance |
| Relato do autor | Observação informada por Luan na conversa | Apresentar como resultado relatado, com suas condições e lacunas |
| Inspeção de código | Comportamento encontrado no fonte preservado | Explicar a implementação daquela revisão; não provar execução física |
| Pendente | Artefato, data ou sequência ainda não recuperada | Formular a coleta necessária, sem converter em resultado |

O histórico organiza a investigação; não substitui a evidência experimental. Um fonte inicial não é necessariamente idêntico ao firmware que passou pelos testes. Isso é especialmente importante porque foram necessárias correções locais de compilação e preparação dos projetos.

## 2. Identificação e alcance das fontes

A Tabela 1 identifica os registros de bancada. As referências `L1:1074`, por exemplo, significam arquivo L1, linha 1074, contando desde a primeira linha do original. Os índices CSV anexos permitem localizar os eventos sem reproduzir credenciais.

**Tabela 1 — Inventário dos logs recebidos.**

| ID | Arquivo | Bytes | Linhas | Conteúdo principal |
|---|---|---:|---:|---|
| L1 | `logs-comissionamento-matter(1).txt` | 136205 | 1487 | Comissionamento do gateway; mensagens do commissioner e do dispositivo |
| L2 | `logs-comissionamento-esp2-led.txt` | 74533 | 796 | Comandos On/Off pelo computador e comissionamento do segundo ESP32 |
| L3 | `logs-comissionamento2-esp-led-onoff-completo-total.txt` | 145084 | 1702 | Boot, invocações pelo gateway, descritores, ACL e binding |
| L4 | `logs-controle-esp-matter-funcional.txt` | 65002 | 646 | Inicialização RF, status, ações de console, pressões RF e respostas Matter |

Fonte: elaboração documental a partir dos arquivos recebidos em 24/11/2026. Um arquivo reúne, em alguns casos, mais de um bloco de execução; sua sequência textual não equivale necessariamente à ordem de captura.

Os hashes completos, calculados sobre os bytes originais, são:

```text
L1  f221ef9cf742ea9889dc7024064f757adfff203dc69c7dbc5f519bd9ad2c8f70
L2  dc73ad50c285244e4bacecc7d563e8eda2b4aa06b52bdcfdd0f613b3a6087f2e
L3  7ccac2248711ee89cbc3272b7fdc7d9c2dd5fb6f08c8e63798d53047496af1e6
L4  8f3df0557a741cb0676d412db2a1f7b569cc12023bbbae8c322cfc43a3537b5e
```

Outras fontes examinadas recebem os seguintes identificadores:

| ID | Material | Papel e limite |
|---|---|---|
| M1 | `monografia(1).pdf` | Referência textual atual; não substitui fonte e log originais |
| C1 | `gateway_ev1527/01_spi/src/main.cpp` | Diagnóstico SPI inicial |
| C2 | `gateway_ev1527/02_rf/src/main.cpp` | Diagnóstico RF Arduino e exportação do perfil |
| C3 | `gateway_ev1527/03_matter_overlay/ev1527.hpp` | Decodificador e filtro de repetições |
| C4 | `gateway_ev1527/03_matter_overlay/rf_adapter.cpp` | Adaptador nativo inicial, anterior às correções locais |
| C5 | `gateway_ev1527/04_target_led/app_main.cpp` | Fonte proposto para o alvo com LED |
| C6 | `gateway_ev1527/tools/` | Preparação de projetos, perfil, captura e utilitários ACL |
| C7 | `rf_profile.h` | Perfil gerado disponível, com A/B e 47 registradores |
| C8 | `configurador_usb/` | Interface gráfica, protocolo e transporte serial |
| C9 | `metricas_gateway/` | Instrumentação posterior; não validada fisicamente nos registros fornecidos |
| D1 | `gateway_ev1527/VALIDATION.md` e testes preservados | Verificações em ambiente de desenvolvimento, datadas em 28/10 |
| D2 | `configurador_usb/VALIDACAO.md` | Verificações da interface, datadas em 18/11 |
| D3 | `metricas_gateway/VALIDACAO.md` | Verificações da instrumentação, datadas em 19/11 |
| R1 | `research/captura_rf_bancada.log` | Extrato preservado com duas linhas SAVED e dump REGS; não captura temporal completa |
| H1 | Mensagens disponíveis do autor | Fullclean/build, comportamento do LED, cadastro e contagens por distância |

**Cuidado com datas:** os timestamps Unix do `chip-tool` foram convertidos para `America/Sao_Paulo`, UTC−03:00. Eles indicam o horário registrado pelo computador, sujeito ao acerto de seu relógio. `I (321542)` é tempo relativo do dispositivo, não data civil. `Compile time` informa compilação, não realização do ensaio. `Last Known Good Time: 2023-10-14...` pertence ao mecanismo temporal da pilha e não data este experimento. A data de envio dos arquivos também não determina quando foram produzidos.

## 3. Cronologia das interações recuperáveis

A Tabela 2 é o índice da reconstrução. Os IDs são estáveis para permitir acrescentar evidências posteriormente. A ordem dos registros sem data representa dependências técnicas recuperadas; não pretende recuperar a ordem exata de cada mensagem ausente.

**Tabela 2 — Cronologia documental do desenvolvimento.**

| Marco | Data ou posição documental | Interação, problema ou decisão | Código/evidência | Resultado e contribuição |
|---|---|---|---|---|
| E00 | 27–28/10, datas escritas no plano | Preparação do roteiro e dos códigos iniciais | Plano, C1–C6, D1 | Antecedente documental ao início indicado em 30/10; não é data de teste físico |
| E01 | 30/10, início informado pelo autor | Início do trabalho de implementação na bancada | H1; histórico integral pendente | Marco inicial declarado; mensagens e horários desse dia ainda precisam ser recuperados |
| E02 | Sem data recuperada, fase inicial | Identificação da placa, porta serial e possibilidade de gravar/monitorar | Projetos PlatformIO, logs de boot posteriores | A operação posterior confirma execução em ESP32; log isolado do primeiro teste de placa não veio nos anexos |
| E03 | Sem data recuperada | Separação entre configuração SPI e sinal demodulado GDO2 | C1, C2 e plano | Evitou tratar o controle como pacote do FIFO do CC1101 |
| E04 | Sem data recuperada | Leitura inicial sem identidade/readback coerentes; pinagem do módulo questionada | Diagnóstico C1 e reconstrução do histórico | Falha elétrica/de conexão investigada antes do decoder; log bruto inicial pendente |
| E05 | Sem data recuperada | Correção da identificação dos terminais do módulo CC1101 | GPIOs em C1/C2/C4; funcionamento posterior em L4 | Tornou possível configurar e operar o rádio; foto e ordem física dos terminais ainda necessárias |
| E06 | Sem data recuperada | Exercício de escrita/leitura do registrador ADDR | C1: 1000 ciclos, alternância 0x5A/0xA5 | Critério de teste presente no código; não há log completo anexado para certificar a contagem final de erros |
| E07 | Sem data recuperada | Primeira recepção com SmartRC e rc-switch | C2, R1 | Reconhecimento dos códigos do controle e do perfil de pulsos |
| E08 | Sem data recuperada | Cadastro temporário de A e B no diagnóstico Arduino | C2, R1:1–2 | A=14363809, B=14363810; 24 bits; formato 1; T registrado=333 µs |
| E09 | Sem data recuperada | Exportação do estado do rádio | R1:3, C7 | Preservação de 47 registradores para migração ao ESP-IDF |
| E10 | Após a captura, data a confirmar | Geração de `rf_profile.h` | C6, C7 | Configuração da recepção deixou de depender apenas de valores ilustrativos |
| E11 | Antes dos testes Matter, data a confirmar | Preparação de ESP-IDF e esp-matter no openSUSE/Fish | `export.sh`, versões e logs de boot | Ambiente operacional; sequência exata das correções de instalação depende do histórico local |
| E12 | Mesma fase | Ajustes de dependências Python e submódulos | Relato reconstruído; arquivos locais pendentes | Necessário distinguir erro do resolvedor e alteração efetivamente aplicada |
| E13 | Mesma fase | Compilação das ferramentas host `chip-tool`/`chip-cert` | Histórico e comandos recuperados | Disponibilizou o commissioner de bancada; log final do host ainda deve ser coletado |
| E14 | Compilação registrada em 12/11 | Exemplo Matter `light_switch` inicial em execução | L3:56–58; prefixo ELF `a4304e382...` | Base Matter anterior à integração RF; data de compilação não fixa data de cada teste |
| E15 | Antes ou durante o comissionamento | Revisão da conectividade entre computador e ESP32 | Reconstrução do histórico; L1/L3 | Descoberta e tráfego local passaram a funcionar; diagnóstico de rede completo pendente |
| E16 | 13/11, 15h24–15h27, trechos host | Comissionamento on-network do gateway | L1; sucesso L1:1074–1075 | Nó 0x7283 incorporado à fabric de ensaio |
| E17 | Após gateway, antes da integração RF | Preparação do segundo ESP32 como alvo OnOff com LED | C5, C6; L2 | Introduziu saída física observável para testar o cliente Matter |
| E18 | Nessa preparação, data não recuperada | Correção do projeto gerado para preservar manifesto de componentes | C6 inicial e relato de correção | Fonte inicial ainda precisa ser comparado à versão local corrigida |
| E19 | Compilação do alvo em 17/11 | Firmware do alvo registrado no boot | L2:341–343; prefixo `cded949ea...` | Diferencia revisão do alvo das revisões do gateway |
| E20 | 17/11, 17h49, trechos host | Envio On e Off do computador ao alvo | L2:3–154 e respostas L2:123/274 | Servidor OnOff respondeu sucesso independentemente da RF |
| E21 | Bloco de dispositivo em L2, sem data civil própria | Conclusão do comissionamento do alvo | L2:664–671 | Confirmação do lado do servidor; não reordenar os blocos somente pela posição no arquivo |
| E22 | 17/11, trechos host | Leitura dos descritores e da ACL inicial | L3:668,819,979–987 | Identificação de endpoints, clusters e administrador existente |
| E23 | 17/11, trechos host | Inclusão da permissão do gateway no alvo | L3:1018–1036,1140,1323–1344 | Autoriza subject 29315 a operar cluster 6, endpoint 1; mantém administrador |
| E24 | 17/11, trechos host | Escrita e leitura do binding no gateway | L3:1375–1377,1483–1500,1664–1670 | Destino 20836, endpoint 1, cluster 6, fabricIndex 1 |
| E25 | Blocos relativos em L3 | Testes `matter esp bound invoke` | L3:287–325 e 506–537 | Sete interações On/Off concluídas com sucesso; também há erro local de console no material |
| E26 | Após binding, antes de L4 | Preparação de `rf_matter_switch` sobre o exemplo oficial | C6 e relato | Integração preservou o cliente/binding do exemplo |
| E27 | Mesma fase | Preservação das configurações e partições da montagem funcional | Histórico, tabela de partições de boot | Evita assumir que o projeto gerado era idêntico ao projeto já comissionado |
| E28 | Mesma fase | Correção da construção de `CommandPathParams` | C4 inicial e correção informada | Resolve incompatibilidade da inicialização com a API utilizada |
| E29 | Antes do teste funcional | Falha de link com símbolos CHIP indefinidos; fullclean e rebuild | H1, log de erro colado | Autor informou sucesso após reconstrução limpa; causa interna exata não demonstrada |
| E30 | Compilação em 17/11; execução sem data civil no log | Boot do gateway com adaptador RF | L4:54–56,145,149 | Prefixo ELF `2ea24693d...`; PARTNUM=00, VERSION=14, MARCSTATE=13 |
| E31 | Sessão L4, tempo relativo | Consulta dos códigos e teste Matter sem RF | L4:206–253 | A/B corretos; ações de console resultam em respostas On/Off de sucesso |
| E32 | Mesma sessão | Pressões A/B passam a originar comandos Matter | L4:295–342 e outros trechos | Evidência integrada de reconhecimento RF e interação com o alvo |
| E33 | Mesma sessão e relato do autor | Repetição, distância e obstáculos | L4 e H1 | Autor observou funcionamento próximo, a 3 m e aproximadamente 7–10 m em visada; não constitui ensaio de alcance máximo |
| E34 | Mesmo estágio funcional | Pressões sucessivas do mesmo botão mantêm o estado | L4:312–328 e H1 | Comportamento compatível com On/Off; não comprova comparação do estado anterior |
| E35 | Após integração; data não fixada | Exclusão desabilita A/B; reinicialização e recadastro | H1 | Cadastro operacional sem recompilação; sequência bruta completa de persistência pendente |
| E36 | Entrega documentada em 18/11 | Configurador USB em Python/Tkinter | C8, D2 | Interface implementada e 15 testes host documentados; validação física pela GUI não confirmada |
| E37 | Entrega documentada em 19/11 | Instrumentação adicional de desempenho | C9, D3 | Código e testes host; não incorporar como firmware validado neste estudo funcional |
| E38 | Após a entrega de métricas | Instalador rejeita forma real do CMake | H1 e C9 | `SRC_DIRS ${SRC_DIRS_LIST}` não aceito pelo verificador literal inicial; build posterior não confirmado |
| E39 | Informado em 24/11 | Resultado agregado em 1, 3 e 5 m | H1; M1, seção 5.2 | 50/50 por condição, 150/150 no total relatado; datas de execução e planilha individual pendentes |
| E40 | 24/11 | Atualização do recorte acadêmico | M1 | Objetivos, método e conclusão passam a corresponder ao fluxo RF→Matter demonstrado |
| E41 | 24/11 | Recebimento dos quatro logs e pedido de reconstrução | L1–L4 e este dossiê | Indexação, separação das revisões e roteiro de coleta da implementação real |

Fonte: elaboração a partir dos materiais identificados na seção 2. Nos marcos sem data, a indicação temporal é uma relação técnica, não uma data atribuída à interação.

## 4. Desenvolvimento por subsistema e importância de cada código

### 4.1. Placa, console e verificação elétrica — E01 a E06

A primeira separação metodológica necessária é entre a placa capaz de executar software, o enlace digital com o rádio e a recepção de um controle. Esses três resultados não são equivalentes. Um boot legível prova execução do programa e funcionamento do caminho serial; uma leitura SPI coerente prova comunicação com registradores; o reconhecimento de A/B acrescenta a recepção e a interpretação temporal.

O material atual não contém o sketch e o log isolados da primeira verificação da placa em 30/10. Os registros posteriores mostram ESP32 clássico com execução multicore, GPIOs de console UART e ESP-IDF `v6.0.2-dirty`. Isso documenta a plataforma efetivamente utilizada, mas não permite reconstruir um hipotético primeiro teste de Blink, sua duração ou o GPIO usado. Esses dados devem ser recuperados antes de narrar esse teste como etapa experimental específica.

O programa C1 foi desenvolvido para testar SPI sem depender da biblioteca CC1101. Ele configura modo 0, clock de 1 MHz, CS manual e espera pela condição de pronto em MISO com timeout de 10 ms. Depois do reset do rádio, lê PARTNUM e VERSION e exercita o registrador ADDR, endereço 0x09. O teste alterna escrita de 0x5A e 0xA5 em 1000 iterações, compara a leitura e restaura o valor original. Seu resultado previsto é `SPI_TEST,attempts=1000,failures=N`.

A alternância foi importante porque um valor fixo lido de um barramento mal conectado pode parecer plausível. PARTNUM igual a zero, isoladamente, não prova falha: esse valor é aceito no próprio código. O diagnóstico combina identificação, resposta a escritas diferentes e ausência de timeout. No histórico reconstruído, as leituras iniciais zeradas motivaram revisão da pinagem; os anexos atuais não preservam o log integral dessa falha nem a saída final do teste de 1000 ciclos. O texto do TCC deve preservar essa distinção.

A Tabela 3 consolida o mapa lógico usado nos fontes. Ela serve à reprodução da montagem e deve ser acompanhada de fotografia do módulo real, identificando a orientação do conector. Os números correspondem a GPIOs, não à posição física dos terminais.

**Tabela 3 — Conexões lógicas usadas no protótipo.**

| Sinal do CC1101 | ESP32 gateway | Função na revisão de recepção |
|---|---|---|
| VCC | 3V3 | Alimentação do módulo |
| GND | GND | Referência elétrica comum |
| SCLK | GPIO18 | Clock SPI |
| SO/MISO | GPIO19 | Leitura SPI e indicação de pronto |
| SI/MOSI | GPIO23 | Escrita de comandos e registradores |
| CSN | GPIO27 | Seleção do rádio, ativa em nível baixo |
| GDO2 | GPIO25 | Transições digitais demoduladas para recepção |
| GDO0 | GPIO26 | Mantido como entrada no ESP32 durante RX; previsto para TX no diagnóstico separado |
| ANT | Antena do próprio módulo | Caminho RF, separado da antena Wi-Fi do ESP32 |

Fonte: C1, C2 e C4; a execução posterior em L4 corrobora a operação do rádio, sem substituir a identificação física do módulo comercial.

No alvo proposto, GPIO21 aciona um LED externo através de resistor de 330 Ω, com retorno ao GND. Essa ligação consta do código/plano preservado. A coleta local deve confirmar que é também a ligação efetivamente usada no segundo ESP32 e preservar uma fotografia identificada.

### 4.2. Recepção Arduino e caracterização digital — E07 a E10

C2 realiza o diagnóstico com SmartRC-CC1101-Driver-Lib 2.5.7 e rc-switch 2.6.4. As duas bibliotecas têm papéis diferentes: SmartRC configura o transceptor; rc-switch interpreta durações e valores do sinal digital. O CC1101 é configurado para recepção ASK/OOK em modo serial assíncrono, com saída em GDO2. Não se utiliza o FIFO como se o controle transmitisse o formato de pacote nativo do CC1101.

O programa disponibiliza registros `RX` com contador, código, comprimento, formato reconhecido e tempo-base. Os comandos `a` e `b` copiam o último quadro para slots em RAM; `dump` exporta os registradores de configuração. Nessa etapa, desligar o ESP32 perde os slots: a persistência em NVS pertence à implementação posterior.

O extrato R1 e o perfil C7 preservam os seguintes valores:

```text
SAVED,A,14363809,24,1,333
SAVED,B,14363810,24,1,333
```

**Tabela 4 — Parâmetros recuperados para o controle selecionado.**

| Parâmetro | Valor | Natureza da informação |
|---|---|---|
| Código A | 14363809 = 0xDB2CA1 | Valor registrado no diagnóstico e utilizado em L4 |
| Código B | 14363810 = 0xDB2CA2 | Valor registrado no diagnóstico e utilizado em L4 |
| Comprimento | 24 bits | Saída registrada do decoder de bancada |
| Formato rc-switch | 1 | Classificação do formato de pulsos, não prova do CI físico |
| Tempo-base preservado | 333 µs | Estimativa fornecida pelo diagnóstico e incorporada ao perfil |
| Sintonia nominal | 433,92 MHz | Configuração do receptor, não medição da portadora |
| FREQ2/FREQ1/FREQ0 | 0x10 / 0xB0 / 0x71 | Valores no dump de registradores |
| Frequência derivada | Aproximadamente 433,919830 MHz | Cálculo sobre os registradores, assumindo cristal de 26 MHz |

Fonte: C2, C7 e R1. Não há série de amostras suficiente em R1 para calcular dispersão do tempo-base ou uma distribuição de erros de decodificação.

A relação usada no cálculo de sintonia é `f = FREQ × f_cristal / 2^16`. O resultado expressa o valor programado no sintetizador sob a hipótese do cristal, sem medir a frequência irradiada pelo controle.

O perfil completo contém 47 bytes, do endereço 0x00 a 0x2E:

```text
0D 2E 2E 07 D3 91 00 00 30 00 00 0F 00 10 B0 71
87 83 B0 02 F8 47 07 30 18 16 1C 04 00 92 87 6B
F8 56 11 EF 2A 14 1F 41 00 59 7F 3F 81 35 09
```

O gerador `tools/profile_from_log.py` verifica a existência do dump completo, dois slots A/B distintos, comprimento de 24 bits, formato 1 e coerência dos parâmetros esperados. Depois produz `RF_PULSE_US`, `RF_CODE_A`, `RF_CODE_B` e `RF_REGS[47]`. Isso liga a etapa de diagnóstico à configuração do firmware nativo e reduz divergências entre as duas implementações.

Há duas versões de `rf_profile.h` nos materiais: o template dentro do pacote inicial contém `#error`, impedindo compilar sem captura; o arquivo gerado disponível na raiz contém os valores reais acima. **O template não deve ser apresentado como arquivo compilado na bancada.** A cópia em `examples/rf_matter_switch/main/` é a fonte prioritária para confirmar a revisão gravada.

C2 também contém `txa` e `txb`, que reproduzem os valores cadastrados e retornam a RX. Essa presença no fonte é uma capacidade proposta do diagnóstico. Nenhum dos quatro logs comprova recepção externa dessa transmissão, e não existe evidência de fluxo Matter→RF integrado. O código TX pode ser mencionado no histórico como recurso separado, mantendo seu estado de validação explícito.

### 4.3. Ambiente de desenvolvimento e ferramentas host — E11 a E16

O desenvolvimento passou de Arduino/PlatformIO, usado para isolar o rádio, para ESP-IDF/esp-matter, usado na integração Matter. Essa transição exige explicar o reaproveitamento dos parâmetros RF e a substituição das dependências de execução; não se trata apenas de trocar o comando de compilação.

Os materiais preservam estas referências de versão:

| Componente | Referência recuperada | Observação |
|---|---|---|
| ESP-IDF | v6.0.2 | Logs exibem `v6.0.2-dirty`; coletar hash e diff local |
| esp-matter | b43e5a8808f6c3cafa33fd5bfa1576bf74dc2fb7 | Hash fixado nos geradores e no plano |
| connectedhomeip | 99a81bd32986c5292b0b1c9245c8e247c2ad717d | Referência preservada na integração; confirmar checkout local |
| Plataforma Arduino/PlatformIO | espressif32 6.9.0 | Valor do manifesto da entrega inicial |
| rc-switch | 2.6.4 | Usada no diagnóstico Arduino |
| SmartRC CC1101 | 2.5.7 | Commit preservado: b8c6af4c7c2214cd77a4e9b2e2cb37b24b393605 |

Fonte: `VERSIONS.json`, arquivos de configuração, fontes de integração e logs. O hash de referência não elimina modificações locais; o sufixo `dirty` requer documentação dessas diferenças.

Os diretórios de trabalho informados são `/home/luan.barros/esp-idf` e `/home/luan.barros/esp/esp-matter`. No computador do autor, o terminal Fish exigiu tratamento específico da exportação do ambiente. A existência de `export.sh` no material e as orientações recuperadas não autorizam supor que esse script possa ser carregado diretamente no Fish. A coleta deve trazer o comando efetivamente utilizado, sem incluir credenciais.

O histórico reconstruído registra dificuldades com restrições de dependências Python, cabeçalhos de submódulos e compilação das ferramentas host. Essas ocorrências devem entrar como decisões de compatibilidade, acompanhadas dos arquivos originais, antes de serem apresentadas como uma sequência factual completa. Em particular, o erro do resolvedor envolvendo `attrs` não deve ser confundido com uma suposta alteração comprovada desse pacote: a alteração recuperada no contexto foi na restrição de `typing-extensions`. Falta o diff local para verificar a mudança exata.

Também foi recuperada uma configuração de ferramentas host com `chip_crypto="boringssl"` e `treat_warnings_as_errors=false`. Esse ajuste pertence ao build host de `chip-tool`/`chip-cert`; não deve ser apresentado como alteração da segurança da comunicação RF ou como configuração universal do firmware. O log final de build e o `out/host/args.gn` devem confirmar a revisão utilizada.

No texto principal da monografia, basta explicar a necessidade de fixar versões e preparar o commissioner. O encadeamento detalhado de erros de instalação, comandos e dependências é mais apropriado a um apêndice de reprodutibilidade. A contribuição principal está no gateway e em sua verificação, sem transformar o capítulo em transcrição de terminal.

### 4.4. Alvo com LED e teste Matter isolado — E17 a E21

C5 cria um nó Matter e um endpoint `on_off_light`. Um callback de atributos verifica endpoint, cluster OnOff e atributo OnOff; em `PRE_UPDATE`, aplica o valor booleano ao GPIO21. O fonte também contém o registro `ACTUATE,t_us=...,on=...` e sincroniza a saída com o atributo após iniciar a pilha.

Esse código fornece uma relação física simples entre um comando de aplicação e uma saída observável. Não existe, nos quatro novos logs, uma série completa desses registros `ACTUATE`; portanto, sua presença no fonte não equivale a uma captura do alvo durante cada uma das tentativas RF. Os logs L2 confirmam respostas de protocolo, e o relato do autor acrescenta a observação do LED.

O preparador `tools/prepare_target.py` cria `examples/rf_target_led` a partir do exemplo oficial. Na revisão inicial examinada, o script remove o diretório `main` e não recopia explicitamente `idf_component.yml`. O histórico de correção indica que foi necessário preservar esse manifesto. Isso demonstra por que o código inicial da entrega não pode ser tratado como cópia final da montagem funcional: deve-se recuperar o preparador corrigido e o `main` local.

L2 registra testes do computador diretamente para o alvo: comando On na linha 3, Off na linha 154 e resultados `Status=0x0` nas linhas 123 e 274. Os carimbos do computador situam esses trechos em 17/11/2026, aproximadamente 17h49. O mesmo arquivo também contém um bloco de comissionamento do dispositivo, concluído nas linhas 664–671. Como os blocos podem ter sido reunidos posteriormente, não se conclui que On/Off foram enviados antes de comissionar somente porque aparecem antes no arquivo.

### 4.5. Comissionamento, ACL, binding e operação — E16 e E22 a E25

O comissionamento prepara o relacionamento de confiança. L1 registra a conclusão do comissionamento do gateway 0x7283 em 13/11, com mensagem explícita de sucesso em L1:1074. A interação normal utiliza sessões operacionais e aparece nos logs com referências CASE. As mensagens PASE do comissionamento não significam, por si, que o transporte de provisionamento usado foi BLE; os registros e a monografia descrevem o procedimento on-network.

O fato de os nós estarem no mesmo Wi-Fi não define o destino dos comandos nem concede permissão para atuar. A implementação usou duas configurações complementares: ACL no alvo e binding no gateway. A Tabela 5 documenta os identificadores desse ensaio, necessários para interpretar os comandos preservados.

**Tabela 5 — Identificadores operacionais da bancada.**

| Elemento | Valor registrado | Significado |
|---|---|---|
| Gateway | 0x7283 = 29315 | Nó que origina solicitações On/Off |
| Alvo | 0x5164 = 20836 | Nó que oferece o servidor OnOff e aciona o LED |
| Administrador do ensaio | 112233 = 0x1B669 | Subject preservado com privilégio administrativo |
| FabricIndex | 1 | Índice local da fabric usada nessas configurações |
| Endpoint cliente e endpoint alvo | 1 | Endpoints utilizados nos registros do ensaio |
| Cluster OnOff | 0x0006 | Funcionalidade acionada |
| Comando On | 0x01 | Solicita estado ligado |
| Comando Off | 0x00 | Solicita estado desligado |

Fonte: L1–L4. Esses valores não são constantes universais nem devem ser copiados para outra fabric sem conferir a configuração.

Em L3:1018–1036, a ACL mantém o administrador com `privilege=5`, `authMode=2`, subject 112233, e acrescenta uma entrada de operação com `privilege=3`, `authMode=2`, subject 29315, limitada ao cluster 6 do endpoint 1. A leitura posterior em L3:1323–1344 mostra as duas entradas. A manutenção do administrador é relevante porque alterar a lista inteira sem preservá-lo poderia interromper a administração usada na bancada.

O binding escrito em L3:1375–1377 é:

```json
[{"node":20836,"endpoint":1,"cluster":6}]
```

L3:1664–1670 mostra a leitura posterior desse destino. O binding foi configurado no endpoint 1 do gateway 0x7283. Seu papel é fornecer ao cliente a relação com o destino; a ACL do alvo autoriza o remetente.

Antes de integrar o rádio, foram usados os comandos:

```text
matter esp bound invoke 0x1 0x6 0x1
matter esp bound invoke 0x1 0x6 0x0
```

L3 contém sete solicitações e sete respostas On/Off de sucesso nesses blocos, além de mensagens locais `Error: -1`. Há oito ocorrências textuais do comando `bound invoke`, incluindo uma sequência de erro e reentrada. Elas não constituem um conjunto planejado de oito tentativas para cálculo de taxa de sucesso. A causa do erro local não está suficientemente documentada para atribuí-la a RF, binding, rede ou firmware.

Essa verificação isolada foi decisiva: estabeleceu um caminho cliente→servidor antes de introduzir a recepção RF. Na operação integrada, o computador não precisa reenviar o comando a cada pressão; o gateway usa o vínculo e a autorização já configurados.

### 4.6. Integração do receptor nativo — E26 a E32

`tools/prepare_matter.py` cria `examples/rf_matter_switch` a partir de `light_switch`, acrescenta o adaptador e insere a chamada de inicialização após iniciar Matter. A estratégia reaproveita a implementação cliente, o endpoint do interruptor e o tratamento de binding do exemplo oficial. O gateway recebe uma entrada RF no lugar da entrada física usual do interruptor.

A versão inicial do gerador exclui `sdkconfig` da cópia e cria sua própria tabela de partições. O histórico informa que foi necessário preservar a configuração da montagem Matter que já funcionava. Os logs de boot mostram layouts com partições adicionais, incluindo OTA, diferentes da proposta inicial de partição única. A descrição final deve usar a tabela efetivamente gravada, coletando `sdkconfig`, `partitions.csv` e informações de build; não se deve afirmar que a montagem usou o layout do template.

O adaptador C4 organiza a execução em quatro partes:

1. **Inicialização do rádio:** configura SPI2 em 1 MHz, executa reset, lê identidade, escreve 47 registradores, realiza calibração e entra em RX. O log funcional registra `PARTNUM=00 VERSION=14` em L4:145 e `MARCSTATE=13` em L4:149. A versão é impressa em hexadecimal pelo código: `14` nesse registro corresponde a 0x14.
2. **Captura das transições:** interrupção em ambas as bordas do GPIO25 calcula duração e guarda horário, nível anterior e sequência. A ISR envia um item para uma fila de 512 elementos. Trabalho de protocolo, gravação NVS e logs ficam fora dela.
3. **Interpretação em tarefa:** a tarefa `rf_worker`, prioridade 5 e stack solicitada de 6144 bytes no fonte inicial, consome a fila, verifica perdas/atrasos e reconstrói quadros. As configurações finais devem ser conferidas no fonte local.
4. **Solicitação Matter:** após reconhecimento de uma pressão válida, a tarefa consulta A/B e chama o cliente esp-matter com On ou Off, sob proteção da pilha.

O fluxograma a seguir identifica as decisões da recepção, sem representar uma validação nova. Sua finalidade é mostrar onde se separam captura, integridade, reconhecimento e execução.

```mermaid
flowchart TD
    A["Transição em GDO2"] --> B["ISR: tempo, nível e sequência"]
    B --> C["Fila e tarefa receptora"]
    C --> D{"Sequência e idade válidas?"}
    D -->|"Não"| E["Reiniciar análise"]
    D -->|"Sim"| F["Decodificar 24 bits"]
    F --> G{"Aprendizagem ou código cadastrado?"}
    G -->|"Não"| C
    G -->|"Sim"| H["Filtro: mensagens iguais e rearme"]
    H --> I{"Pressão aceita?"}
    I -->|"Não"| C
    I -->|"Sim"| J{"Modo de aprendizagem?"}
    J -->|"Sim"| K["Validar e gravar A ou B"]
    J -->|"Não"| L["Solicitar On ou Off via binding"]
```

Fonte: elaboração sobre C3/C4. O diagrama descreve a lógica do fonte preservado; a coleta da revisão gravada deve confirmar os parâmetros.

`ev1527.hpp` implementa o parser restrito ao perfil de bancada. Um símbolo 0 usa aproximadamente alto 1T e baixo 3T; um símbolo 1 usa alto 3T e baixo 1T. O sincronismo usa alto 1T e baixo 31T. O parser acumula 24 bits e só entrega um valor quando encontra o fechamento compatível com o sincronismo. O código utiliza tolerâncias de 40% nos símbolos e de 25% no trecho longo de sincronismo. Esses números são escolhas do algoritmo, não tolerâncias medidas do controle.

`PressGate` exige duas mensagens iguais próximas antes de liberar uma ação e aguarda silêncio de pelo menos 300 ms para rearmar o mesmo código. Não há bit explícito de soltura do botão: a soltura é inferida pela ausência de mensagens. Logo, a frase “uma única ação para toda pressão em qualquer condição” seria mais ampla que a garantia desse algoritmo; interrupções de recepção podem interferir na inferência de continuidade.

Quando o número sequencial revela uma borda perdida, o adaptador reinicia decoder e filtro. Amostras enfileiradas há mais de 500 ms são descartadas. O contador `lost_edges` registra falhas ao inserir bordas na fila; ele não contabiliza tudo que deixou de chegar à antena, toda mensagem rejeitada ou pacotes Matter perdidos. Em L4:209 esse contador está zerado antes dos testes apresentados, o que não prova ausência de perdas ao longo de toda a sessão.

O ponto de tradução é `matter_action(bool on)`. O código seleciona o cluster OnOff e os comandos On ou Off e chama `client::cluster_update(switch_endpoint_id, &req)`. O driver do exemplo utiliza o destino vinculado. O registro `DISPATCH,...queue_result=ESP_OK` expressa o resultado local dessa chamada; a confirmação de aplicação aparece posteriormente no callback e no status da resposta Matter.

O fonte inicial disponível contém `req.command_path={};`. A correção informada no histórico foi a construção explícita:

```cpp
req.command_path = chip::app::CommandPathParams(0, 0, 0, 0, {});
```

Esse trecho documenta a correção recuperada; não é apresentado aqui como patch a executar. A versão local de `rf_adapter.cpp` deve confirmar sua forma final.

Depois ocorreu falha de link com referências a classes de sessão, transporte, descoberta e mensagens CHIP. O autor informou que `idf.py fullclean`, seguido de `idf.py build`, resolveu o problema e permitiu executar `idf.py size` e gravar o firmware. O resultado dá suporte à recuperação do build após reconstrução. Não identifica, sozinho, a causa interna de cada símbolo indefinido. As notas Kconfig do log inicial não foram a falha fatal apresentada: a interrupção estava na etapa de link.

### 4.7. Cadastro persistente e exclusão — E35

O adaptador abre o namespace NVS `rf_map` e trabalha com as chaves `a` e `b`, de 32 bits. Na primeira leitura, uma chave ausente conserva o valor inicial vindo do perfil compilado. Essa decisão ajuda a iniciar a integração com o perfil conhecido, mas deve ser considerada ao testar persistência: ver os mesmos valores depois de reset não basta para provar que eles vieram da NVS se coincidem com os defaults.

`matter esp rf learn a` e `learn b` abrem uma janela de 30 segundos. O primeiro código compatível que vence o filtro é validado e persistido no slot selecionado com `nvs_set_u32` e `nvs_commit`. O programa recusa zero e o mesmo valor simultaneamente em A e B. A associação de funções continua fixa: A→On e B→Off. O cadastro altera valores aceitos; não configura novos protocolos, endpoints, ACL ou binding.

`matter esp rf clear` grava zero em ambos os slots e faz commit. Ele desabilita a associação sem depender da simples remoção de chaves, que poderia restaurar os defaults no próximo boot. O autor informou que A/B deixaram de atuar após `clear` e voltaram a funcionar depois de reaprendidos. Isso documenta a observação funcional relatada. Os novos logs não contêm a sequência completa de `LEARN_SAVED`, consulta, reinicialização, exclusão e nova consulta necessária para auditá-la de forma independente.

Uma evidência especialmente útil a recuperar é `clear → status com zeros → reinicialização → status com zeros → pressionar A/B sem atuação → learn A/B → status restaurado`. Também convém arquivar uma aprendizagem com código diferente do default, se já realizada, para distinguir leitura NVS de recuperação dos valores compilados. Não é necessário refazer agora os ensaios; a prioridade desta reconstrução é localizar o material existente.

### 4.8. Interface gráfica USB — E36

O configurador foi entregue como uma aplicação Python com Tkinter e pySerial, usando o protocolo textual já existente. São três módulos principais: `configurador.py` organiza widgets e operações; `transporte.py` controla a porta em thread; `protocolo.py` interpreta linhas e mantém o estado de aprendizagem, consulta e exclusão.

A aplicação consulta A/B, abre aprendizagem, aguarda `LEARN_SAVED`, faz leitura posterior para conferir o valor e dispõe de teste On/Off e exclusão. `Done` é insuficiente para declarar cadastro salvo. Um registro corrompido não é reconstruído por adivinhação; ausência de confirmação conduz a timeout ou nova consulta. Essa escolha é importante diante da mistura de linhas observada em L4.

O transporte evita bloquear a interface durante leitura serial. O registro de validação D2 documenta 15 testes de protocolo e transporte com pseudo-terminal POSIX. Isso demonstra verificações host da lógica e da serial simulada. Não demonstra abertura visual da aplicação no computador de Luan nem cadastro físico pela GUI; essas verificações permanecem pendentes nos materiais recebidos.

A funcionalidade já demonstrada de cadastrar sem recompilar pertence ao console/firmware. A interface gráfica implementa acesso adicional aos mesmos comandos. Não se deve fundir essas duas afirmações em “o aplicativo completo foi validado em hardware” sem os respectivos registros.

### 4.9. Instrumentação posterior e separação das revisões — E37 e E38

O pacote posterior acrescenta arquivos `rf_metrics.*`, núcleo de ensaios, painel e instalador. D3 registra testes host, limites de memória e verificações de transformação dos fontes. Não há confirmação de build e execução física desse pacote na conversa disponibilizada; pelo contrário, o instalador inicialmente recusou a forma real do CMake.

O projeto utiliza uma lista `SRC_DIRS_LIST`, enquanto o verificador inicial procurava o texto literal `SRC_DIRS "."`. A incompatibilidade era do reconhecimento do instalador, não prova de erro no `idf_component_register` do projeto. A correção orientada e a aplicação final precisam ser recuperadas no diretório local.

Esse ramo deve ficar identificado como desenvolvimento adicional não incluído na validação funcional apresentada. Não se atribuem resultados de latência ou perdas a L4 usando uma versão instrumentada que ainda não foi confirmada na placa.

## 5. Leitura técnica dos quatro logs

### 5.1. L1 — Comissionamento do gateway

Os carimbos host vão de 13/11/2026, 15h24min19s, a aproximadamente 15h27min02s, no horário de São Paulo. L1:1074 registra `Commissioning complete for node ID 0x0000000000007283: success`, seguido de confirmação do commissioner em L1:1075. No bloco do dispositivo aparecem mensagens de conclusão em L1:1445–1454.

O arquivo evidencia comissionamento e operações administrativas. Solicitações `IM:InvokeCommandRequest` também aparecem nessa fase; contar todas como acionamento do LED seria incorreto, porque o comissionamento utiliza invocações de outros clusters. L1 não possui registros `PRESS` ou `DISPATCH` RF.

### 5.2. L2 — Segundo ESP32 e comandos diretos

Os trechos host estão datados em 17/11/2026, aproximadamente 17h49min42s–17h49min57s. Há comandos On/Off dirigidos a 0x5164, endpoint 1, com status de aplicação zero. O boot do alvo informa compilação da aplicação em 17/11 às 17h15min35s e prefixo de hash ELF `cded949ea...`.

O arquivo confirma o servidor acessível e uma revisão própria do alvo. Não contém eventos RF e não demonstra o gateway como origem dessas duas ações, pois nesses trechos o remetente é o `chip-tool`.

### 5.3. L3 — Preparação administrativa e invocação por binding

Os trechos host estão datados em 17/11/2026, 19h03min30s–19h09min34s. As primeiras partes do arquivo são blocos de console do gateway, com reinicialização entre elas e tempos relativos. O prefixo ELF `a4304e382...` e a compilação de 12/11 diferenciam essa revisão do firmware RF de L4.

Há sete resultados `Send command success`, acompanhados de status On/Off zero. Após isso, na sequência textual do arquivo, aparecem leituras e escritas de ACL e binding. Essa composição não deve ser convertida automaticamente em uma cronologia em que comandos funcionaram antes de existir vínculo: os blocos podem ter sido copiados de instantes distintos. O que cada trecho prova é sua própria operação, com a data civil apenas onde existe timestamp host.

### 5.4. L4 — Fluxo integrado RF→Matter

O arquivo registra o boot do firmware compilado em 17/11/2026 às 22h32min43s, com prefixo ELF `2ea24693d...`. Sua execução não tem data civil própria. Inicializa o CC1101, mantém fabric previamente comissionada, consulta A/B e apresenta solicitações operacionais do gateway 0x7283 ao alvo 0x5164.

A Tabela 6 resume a extração documental, destinada a avaliar a qualidade da evidência. Ela não é uma nova campanha de desempenho.

**Tabela 6 — Eventos identificáveis no log funcional L4.**

| Elemento | Quantidade | Interpretação |
|---|---:|---|
| Exchanges de solicitação distintos | 46 | E:43669i a E:43714i, na sessão registrada |
| Exchanges com resposta de comando | 46 | Todos os 46 têm resultado de aplicação `Status=0x0` e callback de sucesso |
| Linhas InvokeCommandResponse | 47 | Uma ocorrência adicional da resposta do exchange 43698; não é nova tentativa |
| Origens identificadas como comando de console | 6 | Ações RF-console On/Off explicitamente digitadas |
| Origens com linha PRESS íntegra | 13 | Código e horário RF identificáveis no texto |
| Origens sem reconstrução segura | 27 | Linhas RF/dispatch misturadas; não completar dados ausentes |
| Ocorrências textuais DISPATCH | 46 | Nem todas têm os campos preservados |
| DISPATCH com campos íntegros | 19 | 6 de console e 13 após PRESS íntegro |
| Retransmissões efetivamente registradas | 7 | Distribuídas por 4 exchanges |

Fonte: extração de L4 por `anexos/extrair_evidencias.py`. A correlação usa identificadores de exchange e sessão para requisição/resposta; a origem RF é atribuída somente quando existe linha PRESS íntegra antes da solicitação correspondente. O CSV inclui as linhas originais de cada associação.

**Não são 46 pressões RF comprovadas, nem 46 tentativas de um ensaio por distância.** O log mistura ações de console e de controle, e não documenta todas as tentativas físicas que poderiam ter deixado de ser reconhecidas. Portanto, o conjunto não fornece denominador para perda de quadros RF nem substitui as contagens de 50 tentativas por distância.

Um trecho íntegro particularmente útil à monografia é L4:312–328: duas pressões A, separadas no tempo, produzem duas invocações On, ambas com sucesso. Essa evidência ajuda a explicar a manutenção do LED ligado por idempotência do comando. Se o gateway tivesse simplesmente suprimido toda segunda solicitação porque o alvo já estava ligado, não se observaria essa segunda invocação On nesse trecho.

Outro trecho útil é L4:330–342. Um código B reconhecido origina Off; o exchange 43682 apresenta retransmissões e termina com `Status=0x0`. Isso distingue um problema eventual na entrega/resposta Matter de ausência de reconhecimento RF. A expressão `??1 ... scheduled` indica agendamento de temporizador; as linhas `<<1` e `<<2` documentam retransmissão efetiva. Nenhum desses registros isolados determina a causa física do atraso.

As linhas misturadas podem resultar da apresentação/captura concorrente dos logs; a causa exata não está demonstrada. Devem permanecer marcadas como corrompidas. Há ainda `Long dispatch time` durante boot e `Error: -1` anterior aos comandos RF válidos. Eles não devem ser omitidos nem convertidos automaticamente em falhas dos ensaios. Avisos de RSSI no driver Wi-Fi, caso utilizados, descrevem Wi-Fi e não RSSI do controle de 433 MHz.

## 6. Resultado funcional e interpretação de repetição

O autor informou 50 tentativas bem-sucedidas a 1 m, 50 a 3 m e 50 a 5 m, totalizando 150 sucessos relatados. O PDF atual já apresenta essas contagens com a ressalva de origem e de falta de registros individuais. Esses resultados podem integrar o capítulo de resultados, mantendo o critério declarado: correspondência entre a função solicitada e o estado observado no LED.

As verificações qualitativas de aproximadamente 7–10 m com visada e da interferência de obstáculos são outro conjunto de observações. Não se deve misturá-las à amostra de 50 tentativas por distância, nem inferir que o alcance máximo seja 10 m. Falta identificar materiais, posição, orientação e quantidade de tentativas no cenário com obstáculos.

Pressionar A repetidamente e manter o LED ligado é compatível com On; pressionar B repetidamente e mantê-lo desligado é compatível com Off. Isso demonstra manutenção do estado comandado no ensaio relatado. Não comprova, por si, que o gateway leu o estado anterior, comparou os dois valores ou deixou de transmitir. O filtro de quadros repetidos dentro de uma pressão e a semântica idempotente de On/Off são mecanismos diferentes e precisam aparecer separados.

## 7. Relação com a monografia atual e conteúdo a desenvolver

M1 já inclui as etapas do protocolo na seção 2.4.1, a distinção de Bridge em 2.4.2 e a configuração da bancada em 4.4. Portanto, o próximo trabalho é aprofundar a implementação com evidências e decisões, evitando repetir apenas a fundamentação. A Tabela 7 organiza a inserção coerente do material.

**Tabela 7 — Destino recomendado do conteúdo recuperado.**

| Seção atual | Material a acrescentar | Evidência de apoio |
|---|---|---|
| 3 Metodologia | Desenvolvimento incremental, critérios de passagem entre subsistemas e categorias de evidência | E02–E35; logs separados por finalidade |
| 3.2 Componentes | Placa exata, módulo CC1101 comercial, antena e montagem do alvo | Fotos e identificação a coletar |
| 3.3 Arquitetura | Papel de cada ligação e distinção entre caminho RF, SPI, IP e configuração USB | Tabela 3; C1–C5 |
| 3.4 Critérios de validação | O que constitui recepção, solicitação, resposta e observação física; sequência efetivamente executada | L4, H1, lacunas de persistência |
| 4.1 Montagem e verificação | Subdividir em placa/serial, pinagem, diagnóstico SPI e preparação do alvo | C1/C5 e registros iniciais pendentes |
| 4.2 Recepção e decoder | Caracterização Arduino, exportação do perfil, parser nativo, ISR/fila e filtro | C2–C4, C7 e R1 |
| 4.3 Cadastro persistente | Chaves NVS, defaults, janela de aprendizagem, validações e semântica do clear | C4 e logs de cadastro a coletar |
| 4.4 Configuração Matter | On-network, identificadores, ACL preservando administrador e binding verificado por leitura | L1–L3 |
| 4.5 Integração | Ponto de tradução On/Off, chamada esp-matter, callbacks e trecho íntegro de A/B | L4 e driver local |
| 4.6 Limites | Revisões não validadas, ausência de TX integrado, perfil único, GUI pendente | D2/D3 e limites dos logs |
| 5.1 Caracterização digital | Publicar valores A/B e T com origem correta, dump e condições | Tabela 4; recuperar RX bruto |
| 5.2–5.4 Resultados | Separar evidência de protocolo, LED observado, repetição e persistência | L4, H1 e contagens agregadas |
| Apêndice de implementação | Códigos essenciais comentados, versões, alterações e comandos administrativos sem segredos | Coleta pelo roteiro Codex |
| Apêndice de registros | Extratos curtos com ID/linha e hash do original; tabela de rastreabilidade | CSVs e catálogo deste pacote |

Fonte: análise da estrutura de M1 e dos artefatos examinados. Não é necessário inserir toda a cronologia no corpo do TCC: o capítulo apresenta a lógica de desenvolvimento; a cronologia completa preserva rastreabilidade em apêndice ou material de apoio.

### 7.1. Texto-base para a metodologia

> O desenvolvimento foi organizado em verificações incrementais dos subsistemas, de modo que a integração dependesse de comportamentos previamente observáveis. Inicialmente foram separados o funcionamento da placa e do console, o acesso SPI ao transceptor e a recepção dos sinais do controle. A etapa de diagnóstico RF forneceu os códigos dos botões, o comprimento das mensagens, uma estimativa do tempo-base e o conjunto de registradores utilizado na migração para ESP-IDF. Em paralelo, preparou-se um alvo Matter com LED para verificar o servidor OnOff independentemente do rádio. Após o comissionamento dos nós e a configuração de autorização e vínculo, foram realizados comandos pelo console do gateway e, posteriormente, integradas as pressões reconhecidas pelo receptor. Essa organização permitiu distinguir falhas de conexão com o rádio, reconhecimento digital, configuração Matter e interação com o alvo.

O parágrafo deve ser acompanhado das evidências e da identificação das etapas iniciais ainda não recuperadas; ele descreve a organização reconstruída, sem atribuir datas não documentadas ou taxas de sucesso às verificações sem log.

### 7.2. Texto-base para a implementação nativa

> A recepção foi implementada por captura de transições da saída GDO2 do CC1101. A rotina de interrupção associa duração e sequência a cada transição e encaminha os registros para uma fila, cuja leitura é realizada por uma tarefa dedicada. O decodificador reconstrói mensagens de 24 bits segundo o perfil temporal previamente observado, enquanto o filtro requer mensagens iguais próximas e utiliza um intervalo de silêncio para rearmar o mesmo código. Após o reconhecimento de uma pressão válida, a tarefa compara o valor recebido aos códigos cadastrados e solicita On ou Off ao cliente esp-matter. A confirmação local da chamada é registrada separadamente da resposta da interação Matter, mantendo a distinção entre processamento da entrada, envio e resultado no servidor.

Os limites numéricos devem ser conferidos no fonte efetivamente gravado antes de fixá-los como parâmetros finais no TCC.

### 7.3. Texto-base para a configuração Matter

> O gateway e o alvo foram preparados como nós da fabric utilizada na bancada. Além do comissionamento, configurou-se no alvo uma entrada de controle de acesso que autoriza o gateway a operar o cluster OnOff, preservando a entrada administrativa existente. No gateway, o binding relaciona o endpoint cliente ao nó e ao endpoint que oferecem a função de destino. A leitura posterior dessas configurações permitiu verificar os valores utilizados no ensaio. Antes da integração RF, invocações On e Off pelo console exercitaram o caminho cliente-servidor; com esse caminho operacional, o código reconhecido na entrada RF passou a selecionar o comando enviado pelo gateway.

Esse texto pode ser sustentado por L1–L3, com os identificadores da Tabela 5 apresentados como valores específicos da bancada.

## 8. Catálogo dos códigos e prioridade de recuperação

Os caminhos relativos da Tabela 8 referem-se aos pacotes de desenvolvimento preservados. O projeto realmente compilado no computador do autor é a fonte de referência para fechar a versão final; o guia separado detalha a coleta.

**Tabela 8 — Arquivos, função e estado de validação.**

| Arquivo ou conjunto | Explicação e importância | Estado que pode ser afirmado |
|---|---|---|
| `01_spi/src/main.cpp` | Isola SPI, identidade e readback antes de usar bibliotecas RF | Fonte examinado; saída bruta do teste físico inicial pendente |
| `01_spi/platformio.ini` | Define plataforma/placa/framework do diagnóstico | Configuração inicial; coletar revisão usada |
| `02_rf/src/main.cpp` | Configura CC1101, recebe com rc-switch e exporta perfil | Valores A/B recuperados; fonte final local ainda necessário |
| `02_rf/platformio.ini` | Fixa dependências do diagnóstico | Base documental para reprodutibilidade |
| `tools/capture_serial.py` | Captura as linhas da etapa Arduino | Utilitário; localizar logs completos produzidos |
| `tools/profile_from_log.py` | Converte cadastro/dump em perfil nativo validando formato | Fonte examinado; perfil gerado disponível |
| `rf_profile.h` gerado | Fixa T, códigos iniciais e registradores na migração | Disponível com 333 µs e A/B utilizados em L4 |
| `03_matter_overlay/ev1527.hpp` | Reconstrói 24 bits e filtra repetições | Testes sintéticos documentados; integração global corroborada em L4 |
| `03_matter_overlay/rf_adapter.cpp/.h` | SPI, ISR/fila, NVS, console e solicitação Matter | Base inicial difere da revisão corrigida/gravada; coletar cópia local |
| `main/app_main.cpp` do gateway | Inicializa nó, endpoint e adaptador RF | Prioridade máxima: não veio como fonte final do projeto local |
| `main/app_driver.cpp` do gateway | Trata o invoke e os callbacks por binding | Prioridade máxima para vincular a chamada RF ao caminho oficial |
| `tools/prepare_matter.py` | Cria o projeto integrado separado | Versão inicial conhecida; alterações locais de configuração pendentes |
| `04_target_led/app_main.cpp` | Nó OnOff e callback de GPIO do alvo | Fonte proposto conhecido; logs mostram revisão de alvo e respostas; coletar final |
| `tools/prepare_target.py` | Prepara alvo a partir do exemplo oficial | Revisão inicial não preserva manifesto explicitamente; coletar correção |
| `tools/merge_acl.py`, `write_acl.py` | Auxiliam preparação da ACL preservando administrador | Utilitários documentados; confirmar se foram efetivamente usados ou substituídos por comando manual |
| `configurador.py`, `protocolo.py`, `transporte.py` | Interface, estados de confirmação e serial | Implementados; 15 testes host documentados; uso físico da GUI pendente |
| `tests/decoder_test.cpp`, `tools_test.py` | Verificam decoder e utilitários sem hardware | Testes sintéticos/host, separados dos resultados experimentais |
| `rf_metrics.*`, `instalar_metricas.py` | Instrumentação e instalação posteriores | Desenvolvimento adicional; não classificar como versão física validada |

Fonte: inspeção dos materiais preservados e registros D1–D3. O rótulo “funcionou” deve acompanhar uma revisão identificável e uma evidência de execução, em vez de ser aplicado indiscriminadamente a todos os arquivos do pacote.

## 9. Lacunas que impedem fechar uma cronologia de todas as interações

O conjunto atual permite explicar tecnicamente a arquitetura e sustentar marcos importantes. Para completar a narrativa de cada interação desde 30/10, faltam os itens abaixo, em ordem de utilidade:

1. **Histórico integral das conversas de implementação**, com datas, mensagens, anexos e respostas, a partir de 30/10. É a fonte necessária para recuperar a ordem exata das decisões e correções sem data. Procurar exportação do ChatGPT em HTML/JSON, preservando somente as conversas pertinentes ao projeto na cópia de trabalho.
2. **Fonte do gateway que estava em funcionamento antes da instrumentação**, incluindo `app_main.cpp`, `app_driver.cpp`, `rf_adapter.*`, `ev1527.hpp`, perfil RF e configurações de build. Se a pasta atual já foi alterada, procurar backups e diferenças Git.
3. **Fonte final do alvo**, com seu manifesto e CMake, para confirmar GPIO, callback e relação com o prefixo ELF do log.
4. **Log inicial SPI e captura RX completa**, incluindo a falha antes da correção da pinagem, o resultado de readback após a correção e as amostras que produziram o perfil. O extrato R1 tem apenas três linhas.
5. **Fotografia da montagem e identificação da placa/módulo**, permitindo mapear sinais aos terminais físicos e documentar antena, alimentação e ligação do LED.
6. **Registros de aprendizagem, clear e reinicialização**, para fechar a demonstração de persistência e separar defaults de armazenamento efetivo.
7. **Comandos e arquivos do ambiente que efetivamente funcionaram**, versões Git, submódulos, alterações de dependências, GN host e build final dos dois firmwares.
8. **Registros individuais já existentes dos ensaios**, com data, distância, sequência A/B e estado observado, sem inventar linhas retroativas para transformar contagens agregadas em planilha contemporânea.

Não se solicita recompilar, regravar ou apagar nada para esta coleta. A prioridade é preservar a versão funcional e recuperar a documentação já produzida. O arquivo `Instrucoes_Codex_Coleta_TCC_2026-11-24.md` transforma essa lista em tarefa concreta para o Codex no computador do autor.

## 10. Bibliografia e fontes técnicas vinculadas à implementação

O TCC já possui referências adequadas para os principais conceitos. A Tabela 9 liga essas referências às escolhas concretas, sem tratar um artigo sobre outro protótipo como comprovação deste hardware.

**Tabela 9 — Papel das referências já presentes na monografia.**

| Referência em M1 | Aplicação no desenvolvimento | Evidência autoral complementar |
|---|---|---|
| Datasheet ESP32-WROOM-32, Espressif | Plataforma de processamento, GPIO/SPI e conectividade | Modelo/foto da placa, fontes e boot |
| Datasheet CC1101, TI | Interface SPI, registradores, estados e saídas GDO | C1/C2/C4, perfil e inicialização L4 |
| DN022, TI | Orientações de recepção OOK/ASK e ajustes de registradores | Dump real; não alegar configuração ótima |
| rc-switch 2.6.4 | Formato digital e diagnóstico da recepção | RX/SAVED do controle, C2 |
| SmartRC-CC1101 2.5.7 | Configuração do rádio no diagnóstico Arduino | C2 e versão fixada |
| ESP-IDF: NVS | API usada para armazenamento persistente | Namespace, chaves e commit em C4; teste bruto pendente |
| Exemplo `light_switch`, esp-matter, revisão fixada | Cliente OnOff, binding e callbacks | Projeto local, L3 e L4 |
| Matter Core / guia de commissioning | Fabric, comissionamento e sessões operacionais | L1/L2; procedimento on-network |
| Matter Access Control Guide | Autorização do gateway no alvo | ACL escrita e lida em L3 |
| Matter Application Cluster Specification: OnOff | Semântica de On, Off e diferença de Toggle | Comandos e repetição em L4 |
| Tkinter / pySerial | Interface local e transporte USB | C8, D2 e eventual teste físico pela GUI |
| Mota, Serôdio e Valente, 2024 | Contextualização acadêmica de desenvolvimento Matter com soluções Espressif | Não substitui fontes do SDK nem demonstra CC1101 deste projeto |

Fonte: bibliografia de M1, fontes preservados e logs. A edição, data e URL de cada entrada devem ser mantidas conforme a verificação bibliográfica da monografia; esta reconstrução não revalida toda a bibliografia externa.

Para o texto final, o código autoral pode ser referenciado como implementação do autor, com versão, data de congelamento e localização em apêndice/repositório. Os logs devem ser identificados por condição de teste e versão, com extratos curtos e hashes completos dos originais. Propostas de firmware, testes sintéticos, resultado relatado e resultado diretamente registrado devem continuar identificáveis mesmo depois da redação acadêmica.

## 11. Arquivos deste pacote e continuidade

O dossiê é acompanhado por um roteiro de coleta para Codex, um índice dos eventos por arquivo/linha, uma tabela das 46 interações Matter de L4 e um resumo JSON com hashes e contagens. O pacote também preserva os fontes de referência disponíveis, com avisos de revisão: eles não são apresentados como a cópia final extraída do computador do autor. O script de extração documental foi criado em 24/11 apenas para esta análise; não faz parte do firmware nem dos testes históricos.

Após a coleta local, deve-se substituir as indicações pendentes por evidências identificadas, inserir as datas das mensagens recuperadas, comparar os fontes entregues com os efetivamente gravados e congelar uma revisão de referência. Só então a cronologia poderá ser descrita como completa para o período recuperado. Até lá, ela já fornece uma base técnica consistente para ampliar os capítulos 3 e 4 sem extrapolar o que foi observado.
