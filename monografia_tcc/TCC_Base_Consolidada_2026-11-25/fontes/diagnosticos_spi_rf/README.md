# Plano experimental — controle EV1527 → CC1101 → ESP32 → Matter → atuação

Preparado em 27/10/2026; revisão de entrega em 28/10/2026 para o TCC Gateway Matter 433 MHz. Este material é um roteiro de engenharia e um conjunto de códigos iniciais; não é um relato de resultados obtidos no hardware do usuário. Os critérios numéricos abaixo são metas propostas. Consulte `VALIDATION.md` para saber exatamente o que foi executado.

## 1. Arquitetura escolhida e limites

Objetivo da primeira implementação: botão A liga e botão B desliga um alvo Matter On/Off. Controle comprado: anúncio MLB2059481532, descrito pelo usuário como RF 433 MHz, 2 botões, EV1527. A página retornou HTTP 403 durante a consulta: não foi possível confirmar conteúdo da embalagem, frequência exata, bateria nem revisão do circuito. “Relé módulo” no título não prova que um receptor acompanhe o controle. Confirmar etiqueta/manual/fotos da unidade recebida.

Fluxo operacional proposto:

1. Pressão do botão fecha uma entrada do controle; seu codificador produz uma mensagem fixa para aquela ação.
2. O circuito RF do próprio controle aplica essa sequência à portadora. O controle não recebe nosso firmware.
3. A antena do CC1101 recebe o sinal; seu modem, configurado em ASK/OOK, fornece a sequência demodulada em GDO2.
4. O ESP32 mede os pulsos, valida o formato cadastrado, filtra repetições e consulta o mapeamento A/B.
5. O ESP32, representado como **On/Off Light Switch Matter**, solicita On ou Off ao alvo vinculado. O alvo tem o servidor OnOff.
6. O comando segue pela rede IP local e o firmware do alvo aciona a saída. Matter não identifica a onda RF: recebe uma interação já traduzida pelo nosso programa.

A configuração de rede e as relações de confiança são feitas por um commissioner. Para a bancada, usamos `chip-tool` e a mesma fabric para gateway e alvo. Depois de comissionados e vinculados, o caminho escolhido é direto entre os nós; o processo `chip-tool` não precisa ficar recebendo cada pressão. O roteador continua necessário. Um controlador com automações é uma alternativa, mas não é obrigatório para este caminho direto [S5,S6].

**O protótipo mínimo não é uma Matter Bridge formal.** Ele é um nó Matter com função de interruptor, cuja entrada física é substituída por RF. Uma Bridge com dispositivos legados representados como endpoints bridged é outra etapa, especialmente relevante para o sentido Matter → atuador RF. É possível chamá-lo gateway na arquitetura do TCC, mas é preciso explicar essa diferença no modelo Matter.

A figura abaixo organiza o caminho de execução e a configuração; autoria própria, proposta deste roteiro. Setas contínuas indicam dados/comandos operacionais; pontilhadas indicam configuração, não passagem obrigatória de cada comando.

```mermaid
flowchart TD
    R["Controle EV1527"] -->|"RF ASK/OOK"| C["CC1101"]
    C -->|"Pulsos GDO2"| E["ESP32: decoder e cliente Matter"]
    E -->|"SPI: configuração do rádio"| C
    E -->|"On/Off pela rede local"| T["Alvo Matter: servidor OnOff"]
    T --> A["LED ou carga"]
    M["Commissioner: chip-tool"] -.->|"Fabric e binding"| E
    M -.->|"Fabric e ACL"| T
    P["App de configuração: etapa futura"] -.->|"Cadastro e mapeamento"| E
```

Neste recorte: somente código fixo, ASK/OOK, cadastro manual, sem classificação automática de tipo de dispositivo. Rolling code permanece fora da implementação. O usuário seleciona a função no aplicativo; o programa não infere “é lâmpada/portão” a partir de um número RF.

## 2. Papel das referências

| Fonte | Uso no desenvolvimento |
|---|---|
| ESP32-WROOM-32 [S1] | Limites elétricos, GPIOs, memória e rádio Wi-Fi/BLE. |
| CC1101 [S2] | SPI, registradores, GDO, modem e modo assíncrono. |
| rc-switch [S3] | Diagnóstico de pulsos e códigos fixos; não projeta a PCB nem controla sozinho os registradores do CC1101. |
| SmartRC/CC1101 [S4] | Camada Arduino para configurar o transceptor. Foi adicionada porque faltava entre SPI e rc-switch. |
| ESP-Matter [S5,S6] | Nó, endpoint, cluster, commissioning, binding e envio de comandos. |
| Mota, Serôdio e Valente (2024) [S7] | Referência acadêmica de um acessório Matter com ESP32-S3, commissioning e interação em ecossistema doméstico. Não demonstra este gateway EV1527/CC1101 e não substitui o código atual do SDK. |
| TI DN022 [S8] | Orientação para ajustar recepção OOK; AGC e banda devem ser avaliados experimentalmente. |

O link MDPI foi normalizado removendo o parêntese final. Artigo: *Matter Protocol Integration Using Espressif’s Solutions to Achieve Smart Home Interoperability*, Electronics 13(11), 2217, DOI 10.3390/electronics13112217.

## 3. O que ter na bancada

Obrigatório para recepção: controle e bateria adequada; placa de desenvolvimento com ESP32-WROOM-32 e USB; módulo CC1101 para a faixa de 433 MHz com antena correspondente; cabo USB de dados; fios curtos; multímetro; computador com VSCode/PlatformIO. Para a etapa Matter: rede Wi-Fi 2,4 GHz e alvo Matter On/Off já disponível, ou um segundo ESP32 com LED e resistor. O roteador deve permitir comunicação local, IPv6 e descoberta multicast; evitar rede guest com isolamento.

Opcionais úteis: analisador lógico com entradas compatíveis com 3,3 V; osciloscópio; outro par ESP32+CC1101 para validar transmissão; receptor RF compatível com o controle para um ensaio de TX. Um receptor com relé não é necessário para RF → Matter.

Hipótese física dos códigos: **placa de desenvolvimento**, não módulo WROOM nu. Se for apenas o módulo metálico de 38 pads, faltam regulador, circuito de EN/boot, USB-UART de 3,3 V e suporte de montagem. A alimentação do módulo ESP32 é 3,0–3,6 V; uma placa pode aceitar 5 V no USB porque inclui regulador. GPIO não recebe 5 V [S1].

Antes de alimentar, identificar o pinout do módulo CC1101 comprado pela serigrafia ou pelo esquema do vendedor. O datasheet da TI descreve o CI, não a ordem dos pinos de todos os módulos comerciais.

## 4. Ligações físicas propostas

A tabela é uma decisão de projeto para o ESP32 clássico, destinada a manter SPI e dados RF separados. Os números são **GPIOs**, não posições físicas no conector.

| CC1101 | ESP32 | Direção/função |
|---|---|---|
| VCC | 3V3 | Alimentação regulada; nunca ligar o CC1101 diretamente ao 5 V USB. |
| GND | GND | Referência comum. |
| SCK/SCLK | GPIO18 | ESP32 → CC1101, clock SPI. |
| SO/MISO | GPIO19 | CC1101 → ESP32, resposta SPI; também sinal de pronto. |
| SI/MOSI | GPIO23 | ESP32 → CC1101, comandos/registradores. |
| CSN/SS | GPIO27 | Seleção SPI, ativa em nível baixo. |
| GDO2 | GPIO25 | CC1101 → ESP32, pulsos demodulados em RX. |
| GDO0 | GPIO26 | ESP32 → CC1101 em TX assíncrono; alta impedância no lado ESP em RX. |
| ANT | Antena do módulo | Sem ligação à antena Wi-Fi do ESP32. |

Use fios inicialmente curtos, por exemplo 10 cm ou menos como escolha de bancada. Coloque desacoplamento próximo ao módulo: 100 nF cerâmico e, se necessário, 10 µF entre VCC/GND, respeitando polaridade. É proposta de montagem, não substitui o esquema de referência do módulo. Meça 3,3 V no conector durante operação Wi-Fi e procure quedas/reinicializações. Não alimente simultaneamente por fontes conflitantes.

O controle é sem fio: não ligar sua bateria nem seus botões ao ESP32. Não aplicar os 12 V de uma bateria de controle a nenhum GPIO.

Se usar o alvo opcional: **GPIO21 do segundo ESP32 → resistor de 330 Ω → ânodo de LED → cátodo ao GND**. Pode conferir o cálculo pela corrente desejada e Vf do LED. O LED é a carga da primeira prova; não é necessário montar circuito de rede elétrica.

Não usar GPIO6–11, ligados à flash do WROOM. Evitamos pinos de strapping para SPI/CC1101 nesta proposta. O exemplo oficial ainda usa um botão físico de BOOT para reset/controle; revisar no menuconfig do BSP se está em GPIO0. Isso é independente dos GPIOs RF.

## 5. O que passa por cada ligação

SPI não é a onda RF. Neste projeto, o ESP32 usa SPI para sintonizar e configurar o CC1101; o dado recebido chega pelo GDO2. Em TX de bancada, o ESP32 gera tempos altos/baixos no GDO0 e o CC1101 produz a portadora modulada.

Usamos **modo serial assíncrono** do CC1101. Não usamos `CheckRxFifo()`/`ReceiveData()` para tentar interpretar este controle como pacote nativo do CC1101. O FIFO faz sentido com o formato de pacote configurado apropriadamente; EV1527 não adota automaticamente esse formato. A seção 27.1 da TI documenta a operação assíncrona [S2].

Para EV1527 conforme a folha de dados [S9], o quadro inclui 20 bits de identificação e 4 de dados. No formato estudado, 0 e 1 são representados por pares de durações 1T/3T e 3T/1T, e sincronização por 1T/31T. **T deve ser medido.** Um valor de 350 µs é ilustrativo, não uma medição do controle comprado. Nesse exemplo, 24×4T+32T = 128T = 44,8 ms por repetição completa. O controle pode enviar várias repetições por pressão.

A sintonia inicial é 433,92 MHz, hipótese para a nova unidade. O controle antigo citado no histórico era 433,42 MHz: não transportar essa frequência para o novo sem verificar. Um analisador lógico mede o envelope/pulsos, não mede a portadora de 433 MHz. Para confirmar frequência RF, usar documentação da unidade, SDR/analisador de espectro, ou ensaio de sintonia cuidadosamente registrado.

## 6. Sequência de desenvolvimento e critérios de passagem

| Etapa | Entrada → saída observável | Critério proposto |
|---|---|---|
| 0. Inspeção/alimentação | Montagem → tensão e continuidade | Pinout confirmado; alimentação estável; sem curto. |
| 1. SPI | ESP → registradores CC1101 | 1000 ciclos de escrita/leitura sem erro; identidade coerente em reinicializações. |
| 2. RX | Controle → pulsos/código serial | A/B repetíveis; 24 bits e perfil compatível confirmados em várias pressões. |
| 3. TX opcional | Código cadastrado → outro receptor | Outro receptor reconhece A/B; não confundir log TX com recepção. |
| 4. Matter isolado | `chip-tool` → alvo | Comissionar e comandar On/Off sem RF. |
| 5. Binding | Console do interruptor → alvo | Comandos diretos funcionam com ACL e binding corretos. |
| 6. RF + Matter | Botão → estado físico | Uma ação por pressão; A liga/B desliga; registrar perdas e latência. |
| 7. Configuração/app | Cadastro → NVS e vínculo | Reiniciar sem perder cadastro; exclusão e troca de alvo controladas. |
| 8. Avaliação | Cenários → evidência | Logs, estado do alvo e observação física separados. |

Não avançar sobre falha intermitente de SPI. Pelo histórico do projeto, pressionar/remover o módulo alterava a detecção: se isso voltar a ocorrer, investigar conector/solda/alimentação antes do software de protocolo. O histórico é uma pista, não diagnóstico comprovado desta montagem.

### Etapa 1 — SPI independente

Abra `01_spi` no PlatformIO. Ele não depende das bibliotecas de rádio. Se a placa for uma DevKit clássica, o ambiente `esp32dev` é ponto inicial; confirmar o modelo real.

```bash
pio run -d 01_spi
pio run -d 01_spi -t upload --upload-port COM5
pio device monitor --port COM5 --baud 115200
```

Trocar COM5 pela porta real. No Linux: `/dev/ttyUSB0` ou `/dev/ttyACM0`. O programa lê PARTNUM/VERSION e exercita o registrador ADDR, restaurando-o. Uma versão não nula sozinha não prova comunicação; o readback alternado testa mais linhas. Repetir com desligamento/ligamento e sem tocar nos conectores. O timeout evita espera eterna quando MISO não fica pronto.

Com analisador lógico: CSN cai, MISO deve indicar pronto, SCLK tem bursts em modo 0, MOSI leva endereço/dado. MISO sempre 1 sugere circuito desconectado/pino trocado; sempre 0 também exige conferência de identidade/readback. Não diagnosticar apenas por uma mensagem “getCC1101=true”.

### Etapa 2 — RX com rc-switch

Abra `02_rf`. As versões são fixadas no `platformio.ini`. Esta etapa usa Arduino/PlatformIO; não é o mesmo ambiente de compilação do ESP-Matter.

```bash
pio run -d 02_rf
pio run -d 02_rf -t upload --upload-port COM5
python -m pip install -r tools/requirements.txt
python tools/capture_serial.py COM5 bancada.log
```

Feche outros monitores da mesma porta. Pressione A longe o suficiente para evitar saturação por proximidade extrema; comece por cerca de 1 m. Observe `RX,millis,contador,codigo,bits,protocolo,pulso_us`. Faça ao menos 20 pressões separadas de A e 20 de B, com intervalo de 1 s. Anote estabilidade do código, comprimento e distribuição de tempos.

Digite `a` depois de receber A e `b` depois de receber B. Esses comandos guardam **o último quadro recebido em RAM**; confira a linha `SAVED` para não salvar um controle de vizinho ou o botão errado. A NVS persistente aparece na etapa Matter. Digite `dump` depois de terminar o cadastro para exportar 47 registradores.

O código usa 203,125 kHz de banda e 4,8 kbaud como início experimental, AGC 04/00/92 a partir da orientação DN022, sem alegar configuração ótima. O offset empírico da biblioteca antiga é zerado. Não estreite banda antes de confirmar frequência. Se houver pulsos e nenhuma decodificação, confira tempos, polaridade, sinal/ruído e formato. Protocol=1 da biblioteca é evidência do formato de pulsos, não identificação inequívoca do fabricante do CI.

Se o sinal for 24 bits e protocolo 1, gere o perfil:

```bash
python tools/profile_from_log.py bancada.log 03_matter_overlay/rf_profile.h
```

O gerador recusa perfis incompatíveis, A/B iguais, tempos muito divergentes e configuração diferente da prevista. Ele lê registradores reais, não inventa parâmetros para a etapa IDF. Por isso o `rf_profile.h` entregue contém intencionalmente `#error`: falta a captura do seu controle. O cálculo da frequência assume cristal de 26 MHz no módulo CC1101; confirmar antes de usá-lo como medição.

### Etapa 3 — TX RF, complementar

No firmware `02_rf`, após cadastro, digite `txa` ou `txb`. A rotina desliga recepção, muda o CC1101 para TX assíncrono, reproduz valor/comprimento/protocolo/tempo com 8 repetições e retorna a RX. Use antena e potência inicial baixa. Só há transmissão quando o comando serial é dado.

Um único CC1101 é half-duplex: ele não valida seu próprio TX recebendo simultaneamente. Use outro ESP32+CC1101 com o mesmo `02_rf` em recepção, ou receptor comercial compatível. Se não tiver outro receptor, observar GDO0 com analisador lógico valida apenas os pulsos digitais; não comprova emissão RF nem atuação.

O teste não transforma o controle comprado em receptor. O controle continua sendo transmissor. TX não é necessário para o caminho principal, mas permite estudar a outra direção e testar captura/reprodução de código fixo.

### Etapa 4 — Matter sem RF

Comece pelo exemplo oficial `light_switch` e um alvo On/Off. O ESP32 clássico tem Wi-Fi/BLE, mas não rádio 802.15.4 para Thread nativo. Portanto, o gateway usará Matter sobre Wi-Fi. Para o primeiro ensaio, prefira alvo Matter Wi-Fi para não adicionar Thread Border Router. Um alvo Thread requer infraestrutura Thread apropriada [S1,S5].

Fixe o SDK pelo hash de `VERSIONS.json`: `b43e5a8808f6c3cafa33fd5bfa1576bf74dc2fb7`. A documentação/repositório consultados recomendam ESP-IDF v6.0.2 para esse contexto. Não misturar APIs de `main` futuro, esp-matter antigo e Arduino 2.x. A pinagem física permanece a mesma ao trocar o firmware.

No Windows, usar VSCode/WSL2 conforme a documentação da Espressif. USB precisa ser encaminhado para a distribuição; Bluetooth/mDNS no WSL pode acrescentar obstáculos. Para o commissioner de bancada, Linux nativo ou Raspberry Pi com `chip-tool` é uma alternativa prática. O build pode ficar no WSL. Consultar pré-requisitos oficiais [S5], instalar dentro do filesystem Linux, não em `/mnt/c`.

Esqueleto de preparação em diretório de trabalho escolhido por você:

```bash
git clone --branch v6.0.2 --recursive https://github.com/espressif/esp-idf.git
cd esp-idf
./install.sh esp32
source ./export.sh
cd ..
git clone https://github.com/espressif/esp-matter.git
cd esp-matter
git checkout b43e5a8808f6c3cafa33fd5bfa1576bf74dc2fb7
git submodule update --init --depth 1
cd connectedhomeip/connectedhomeip
./scripts/checkout_submodules.py --platform esp32 linux --shallow
cd ../..
./install.sh
source ./export.sh
```

Em cada terminal novo exportar os ambientes IDF e Matter. O download/build é grande; executar no computador de desenvolvimento. Os comandos de instalação podem mudar com a distribuição; usar os pré-requisitos do checkout fixado.

Antes do overlay, compile o exemplo oficial puro:

```bash
cd examples/light_switch
idf.py set-target esp32
idf.py menuconfig
idf.py build
idf.py size
idf.py -p /dev/ttyUSB0 flash monitor
```

Conferir BSP/botão e tamanho de flash real. O exemplo padrão pode habilitar OTA; se houver estouro de partição, usar uma cópia com a partição única de desenvolvimento fornecida, sem simplesmente declarar que a flash tem 8 MB. O WROOM-32 documentado possui 4 MB [S1]. Guardar versão, sdkconfig, mapa de tamanho e hashes junto aos resultados.

No console do dispositivo, conectar ao Wi-Fi de laboratório:

```text
matter esp wifi connect [ARGUMENTOS_SENSIVEIS_REDACTADOS]
```

Não publicar a senha nos logs do TCC. Com janela de commissioning aberta, usar o PIN **mostrado/configurado no firmware**. O PIN [PIN_DE_EXEMPLO_REDACTADO] aparece em exemplos de desenvolvimento, mas não presumir que ele serve para um produto comprado. O caminho on-network evita depender de BLE no computador:

```bash
chip-tool pairing onnetwork 0x7283 [ARGUMENTOS_SENSIVEIS_REDACTADOS]
```

Comissionar o alvo pelo QR/PIN real no mesmo commissioner/fabric, usando outro Node ID (aqui `0x5164`). Para produto Wi-Fi novo, a sintaxe do checkout pode ser:

```bash
chip-tool pairing code-wifi 0x5164 SSID SENHA CODIGO_QR_DO_ALVO
```

Confirme em `chip-tool pairing code-wifi --help`. Em alvo já comissionado, abrir janela de compartilhamento/multi-admin no administrador atual ou usar um alvo de laboratório novo; não presumir que um Node ID de outro ecossistema pertence à nossa fabric. Guardar o armazenamento do `chip-tool`; não executar os passos com perfis diferentes ou alternar entre usuário normal e sudo.

Descobrir o endpoint do alvo, em vez de supor que é 1:

```bash
chip-tool descriptor read parts-list 0x5164 0
chip-tool descriptor read server-list 0x5164 1
chip-tool onoff on 0x5164 1
chip-tool onoff read on-off 0x5164 1
chip-tool onoff off 0x5164 1
```

Substituir 1 pelo endpoint que apresenta cluster OnOff (6). Se o alvo não responder aqui, ainda não investigar RF.

Alvo opcional fornecido: `04_target_led/app_main.cpp`. `python tools/prepare_target.py /caminho/esp-matter` cria `examples/rf_target_led` a partir do projeto oficial, substitui somente o main da cópia e usa partição única. Compile para o segundo ESP32, conecte o LED indicado, comissione como alvo. O contador `t_us` do alvo não compartilha origem temporal com o gateway.

### Etapa 5 — Binding e ACL

São duas configurações distintas: **binding** diz ao interruptor qual alvo contatar; **ACL** permite ao interruptor operar esse alvo. Mesmo Wi-Fi não basta. Usamos vínculo unicast e um só alvo para facilitar a avaliação [S6].

1. Ler ACL do alvo com `chip-tool accesscontrol read acl 0x5164 0`.
2. Copiar o array JSON da fabric utilizada para `acl_existing.json`, preservando administradores e permissões já existentes. Não copiar a linha de log inteira.
3. Rodar `python tools/merge_acl.py acl_existing.json acl_merged.json --gateway 0x7283 --endpoint 1`. O script acrescenta privilégio Operate (3) para o gateway, limitado a cluster 6/endpoint 1, e preserva as entradas existentes. Ajustar endpoint.
4. Revisar o JSON e aplicar com `python tools/write_acl.py /caminho/chip-tool acl_merged.json --target 0x5164`. Ler a ACL novamente. Se exceder capacidade da lista, revisar a organização sem remover o administrador.
5. Escrever binding no endpoint do interruptor, usando o endpoint que ele imprimiu no boot:

```bash
chip-tool binding write binding '[{"node":20836,"endpoint":1,"cluster":6}]' 0x7283 1
chip-tool binding read binding 0x7283 1
```

20836 é 0x5164 em decimal; 29315 é 0x7283. Não misturar esses números. O exemplo usa endpoint local 1 e remoto 1 por conveniência, mas são identificadores de papéis diferentes.

Testar do console do gateway antes de RF:

```text
matter esp bound invoke 0x1 0x6 0x1
matter esp bound invoke 0x1 0x6 0x0
```

On=1, Off=0. O cluster escolhido é 6. Toggle=2 fica fora do comportamento inicial, pois repetições podem inverter duas vezes e esconder erros. On/Off são idempotentes: repetições mantêm o estado desejado.

### Etapa 6 — Integrar RF ao exemplo oficial

Depois de gerar `rf_profile.h` com dados reais:

```bash
python tools/prepare_matter.py /caminho/esp-matter
cd /caminho/esp-matter/examples/rf_matter_switch
idf.py set-target esp32
idf.py menuconfig
idf.py build
idf.py size
idf.py -p /dev/ttyUSB0 flash monitor
```

O preparador confere o commit, recusa sobrescrita e cria projeto separado. Copia o exemplo oficial `light_switch`, adiciona o adaptador após a inicialização Matter e mantém o código oficial de cliente e callbacks. Não edita o exemplo original. A partição única comporta a aplicação de desenvolvimento sem OTA duplicada; conferir o binário gerado.

A troca de tabela de partições pode invalidar NVS de um firmware anterior. Se necessário, apagar a flash **da placa de desenvolvimento selecionada**, conscientemente, com `idf.py erase-flash`, e comissionar novamente. Não fazer esse apagamento automaticamente em cada build.

O overlay contém um driver SPI IDF pequeno, carregando os registradores exportados da bancada. Em RX usa GDO2; não depende de Arduino nem tenta compilar rc-switch dentro do ESP-Matter. O decodificador nativo é propositalmente limitado ao formato confirmado de EV1527/24 bits. Não representa suporte nativo a todas as famílias da rc-switch. Para suportar outras famílias, portar e testar o decodificador correspondente ou integrar Arduino como componente com versões compatíveis; é outra tarefa, não uma opção de menu mágica.

Tratamento de pulsos: ISR registra nível/duração/sequência numa fila; tarefa decodifica; perda de fila quebra a sequência e descarta o quadro; amostras atrasadas mais de 500 ms são descartadas. Exigem-se duas mensagens iguais, e uma nova ação do mesmo código exige intervalo de 300 ms sem quadros desse código. Como o parser precisa encontrar sincronismo antes de validar os quadros, a decisão pode exigir observar partes de três ou mais repetições; não prometer resposta instantânea. Esses limiares são decisões iniciais, sujeitos a ensaio. Eles podem limitar toques muito rápidos. Não há leitura de botão solto no controle que justifique prometer detecção perfeita de release.

A ISR não executa Matter, não grava NVS e não faz impressão serial. O envio usa `ScopedChipStackLock` e `client::cluster_update`, seguindo a API do exemplo. A chamada aceita/enfileira a solicitação; **DISPATCH não comprova atuação**. O callback oficial informa sucesso/falha da interação; a saída física deve ser observada separadamente.

A captura atual usa GPIO/interrupt, adequada para investigar e comparar, mas pode perder precisão durante Wi-Fi/flash. `lost_edges` conta somente falhas ao inserir na fila; ele não detecta toda borda perdida antes da ISR. Comparar com analisador lógico para avaliar essa segunda classe de perda. Se os ensaios mostrarem perdas, a evolução recomendada é RMT RX com buffers e descarte de overflow, antes de aumentar tolerâncias indiscriminadamente. RMT mede os pulsos já demodulados; não recebe diretamente 433 MHz. Não é entregue uma segunda implementação RMT neste pacote [S10].

Comandos adicionais do console:

```text
matter esp rf status
matter esp rf learn a
matter esp rf learn b
matter esp rf action on
matter esp rf action off
matter esp rf clear
```

`learn` abre janela local de 30 s, exige duas mensagens compatíveis e salva o código em NVS. A/B iguais e código zero são recusados. A→On e B→Off estão fixos neste MVP. `clear` desabilita os dois códigos em NVS; o perfil não é automaticamente reativado depois de reiniciar. `action` isola Matter sem precisar pressionar o controle. Valores da NVS têm precedência sobre os valores iniciais do perfil.

## 7. Aplicativo: planejamento concreto da próxima camada

O aplicativo continua parte do objetivo do TCC. **Este pacote entrega cadastro por console e propõe a interface do aplicativo; não entrega um aplicativo móvel completo.** Separar essa etapa evita atribuir falhas de rádio ao app. O primeiro firmware já contém a operação que o aplicativo deverá invocar: abrir janela de cadastro, confirmar A/B e persistir.

Telas propostas:

1. Encontrar gateway e verificar versão/conectividade.
2. Selecionar manualmente família EV1527 e modo escuta ou emissão (emissão desabilitada até ser implementada no firmware integrado).
3. Iniciar cadastro, pressionar A/B, apresentar código e ação selecionada; exigir confirmação.
4. Escolher alvo Matter On/Off e exibir endpoint descoberto, sem exigir que usuário final digite IDs técnicos.
5. Salvar, testar ação, mostrar vínculo e remover cadastro.

Modelo interno de cadastro proposto:

```json
{
  "schema_version": 1,
  "rf_family": "EV1527",
  "mode": "listen",
  "frequency_hz": 433920000,
  "bits": 24,
  "code": "VALOR_CAPTURADO",
  "pulse_us": "VALOR_MEDIDO",
  "action": "on",
  "matter_local_endpoint": 1
}
```

O destino do MVP fica na Binding Table do endpoint local. Salvar um texto `target_node_id` na NVS, sozinho, não cria binding nem ACL. O app pode operar de duas maneiras: (a) ser apenas configurador local do gateway, deixando commissioning/binding a um administrador externo; (b) integrar SDK de commissioner/controller Matter para ter autoridade de configurar os dois dispositivos. Para o produto final com configuração centralizada no próprio app, planejar (b); para validar o TCC incrementalmente, começar por (a) e documentar essa limitação.

Transporte proposto para o configurador: serviço local autenticado, por exemplo BLE dedicado após provisioning ou API local com autenticação. Não confundir esse serviço com o serviço BLE de commissioning Matter. Definir separação de estados, segredo por dispositivo e janela física de cadastro antes de expor escrita na rede. O protótipo entregue usa apenas USB/console para cadastrar. Não guardar SSID/senha dentro do JSON dos botões.

Contrato sugerido para futura API (ainda não implementado): `start_learn(slot, timeout)`, `get_candidate()`, `confirm_candidate(slot, action)`, `list_mappings()`, `remove_mapping(slot)`, `test_action(slot)`. Implementar o handler colocando mensagens na mesma fila da tarefa RF; não escrever a NVS a partir da ISR. A seleção de destino e a ACL deverão passar pela camada Matter com credenciais da fabric.

### Validação posterior com Alexa/Google e outros ecossistemas

A primeira prova com chip-tool não comprova que o botão apareça como gatilho de rotina em todos os aplicativos. Ensaiar separadamente o commissioning, a exposição do tipo On/Off Light Switch, a possibilidade de binding e as funções oferecidas pelo controlador selecionado. Registrar modelo e versão do controlador. Uma alternativa com Generic Switch e automação depende de suporte aos eventos daquele tipo; ela não é o firmware deste pacote. Não alterar silenciosamente o modelo de dispositivo só para obter um ícone no aplicativo. A demonstração direta proposta continua distinta de integração de rotinas de um assistente.

## 8. Caminho inverso: Matter → RF

A rotina `txa/txb` é código de bancada. Ela não é automaticamente chamada por Matter no overlay. Para uma fase futura de emissão integrada:

- Criar endpoint servidor OnOff representando um atuador RF, em vez de usar apenas o cliente OnOff do interruptor.
- No callback de comando/atributo, colocar uma solicitação numa fila de TX, sem bloquear a tarefa Matter.
- A tarefa RF muda RX→TX, gera a forma de onda cadastrada (idealmente RMT TX), termina, retorna a RX e evita reprocessar seu próprio eco.
- Sem retorno do atuador RF, informar “comando enviado/estado estimado”, não “estado físico confirmado”.

Essa extensão precisa de receptor/atuador RF real e novo teste de coexistência. Não se pode verificar acionamento do destino RF só porque `send()` retornou. Não colocar relé na placa do gateway apenas para dizer que existe atuação: o alvo deve corresponder ao cenário que o trabalho pretende demonstrar.

## 9. Avaliação experimental

Arquivos: `docs/trials.csv` e `tools/analyze_trials.py`. Não há resultados fictícios na planilha. Cada linha representa uma pressão planejada e observada, não cada repetição de quadro RF. Isso evita reportar taxa artificialmente alta.

| Cenário proposto | Condição | Amostra inicial sugerida |
|---|---|---|
| Referência | 1 m, visada, A/B alternados, intervalo 1 s | 100 pressões |
| Distância | 3 m, 5 m e 10 m, mesma orientação | 100 por condição, se espaço permitir |
| Obstáculo | Uma parede; registrar material/posição | 100 |
| Orientação | Controle/antena em orientações definidas | 100 por condição |
| Pressão longa | Manter botão por 2 s | 20; contar duplicações |
| Pressões rápidas | Intervalos 100/300/500/1000 ms | 20 por intervalo; explicitar limiar de 300 ms |
| Rede indisponível | Desligar AP de laboratório após commissioning | 20; RF deve continuar identificável, atuação deve falhar |
| Alvo indisponível | Desligar somente o alvo | 20; distinguir envio de confirmação |
| Reinicialização | Reiniciar gateway e alvo separadamente | 10 ciclos; NVS/binding e reconexão |
| Código não cadastrado | Outro controle próprio, mesma família | 100; não deve acionar |
| Ambiente quieto | Sem pressionar controles | 30 min; registrar ações indevidas por tempo |
| Wi-Fi ativo | Tráfego local controlado, sem alterar RF | 100; registrar `lost_edges`, resets e heap |

A amostra inicial não garante representatividade de todo o mercado. Alterar apenas uma variável por comparação, alternar a ordem das condições quando possível, registrar bateria, firmware, perfil RF, antena, posição e rede. Evitar ensaios simultâneos não controlados de múltiplos controles.

Campos `rf_ok`, `matter_ok` e `physical_ok`: 0/1 observados. `rf_ok`: uma pressão gerou identificação válida; `matter_ok`: interação Matter confirmada, não só DISPATCH; `physical_ok`: carga/LED atingiu o estado esperado. `duplicate_actions`: ações adicionais, ainda que On idempotente esconda a repetição visual. `latency_ms`: deixar vazio se não foi medida. Não converter vazio em zero.

A análise calcula proporções, intervalo de Wilson de 95% para sucesso físico, total de duplicações e mediana/p95 de latência entre tentativas bem-sucedidas com medição. A taxa e o número de falhas devem acompanhar a latência; excluir falhas do tempo não as torna sucesso.

```bash
python tools/analyze_trials.py docs/trials.csv
```

Latência tem definições diferentes:

- RF primeiro pulso → decodificação: mede recepção/repetições/filtro.
- Pressão física → mudança física do alvo: latência ponta a ponta.
- Decodificação → callback de sucesso Matter: só parte do caminho.

**Não subtrair `esp_timer_get_time()` de dois ESP32 diferentes.** Seus relógios iniciam separadamente. Para medir o sistema inteiro com referência comum: analisador lógico no GDO2 e na saída GPIO21 do alvo opcional, com GND comum entre as placas de bancada e sem unir seus 3V3; ou osciloscópio/fotodiodo observando a carga real e uma referência da pressão. GPIO21 marca acionamento elétrico do LED, não tempo óptico exato. Não interligar analisador a rede elétrica. Vídeo pode dar aproximação com resolução limitada pela taxa de quadros. RSSI lido muito depois do evento não representa necessariamente a potência do quadro recebido.

## 10. Diagnóstico por sintoma

| Sintoma | Primeiro teste |
|---|---|
| CC1101 só aparece ao mexer no conector | Etapa SPI, continuidade, alimentação e solda; não iniciar Matter. |
| SPI funciona, GDO2 sem sinal reconhecível | Conferir antena/faixa/sintonia/modulação/pino; observar forma de onda. |
| GDO2 tem pulsos, rc-switch sem código | Temporização, polaridade, ruído, protocolo ou sinal não compatível. |
| rc-switch funciona, overlay não | Verificar 24 bits/protocolo 1, T exportado, registradores e perdas/jitter de ISR. |
| `chip-tool onoff` funciona, binding não | Fabric, endpoint, ACL e Binding Table. |
| Console bound funciona, RF não atua | Cadastro A/B, NVS, parser e fila; conferir PRESS e DISPATCH. |
| DISPATCH aparece, alvo não atua | Callback de erro, sessão CASE, rede, permissões e observação do alvo. |
| Múltiplas ações por pressão | Duração das repetições/intervalo de silêncio; evitar Toggle. |
| Perdas com Wi-Fi/NVS | Medir filas/latência; diminuir trabalho bloqueante e considerar RMT. |
| Build não cabe | `idf.py size`, desabilitar recursos não usados/OTA na cópia; não falsificar flash. |

## 11. Entregáveis do pacote e estado

- `01_spi`: código de teste físico/SPI sem biblioteca CC1101.
- `02_rf`: recepção `rc-switch`, cadastro temporário, transmissão e dump de configuração.
- `03_matter_overlay`: adaptador IDF, decoder restrito, supressão de repetição e cadastro NVS; perfil real ainda deve ser gerado.
- `04_target_led`: alvo Matter opcional com segundo ESP32.
- `tools`: captura serial, geração de perfil, preparação dos projetos, ACL e análise de ensaios.
- `tests`: testes sintéticos do decoder e lógica de repetição.
- `docs/trials.csv`: cabeçalho de coleta, sem dados inventados.
- `VERSIONS.json` e `VALIDATION.md`: ambiente-alvo e verificação realizada.

O primeiro marco útil é obter logs estáveis de A/B e um dump de registradores. Depois, commissioning e binding são validados isoladamente. Só o ensaio físico completo autoriza escrever no TCC que o gateway acionou dispositivos Matter.

## 12. Fontes consultadas

[S1] Espressif. ESP32-WROOM-32 Datasheet v3.8. https://documentation.espressif.com/esp32-wroom-32_datasheet_en.html

[S2] Texas Instruments. CC1101 datasheet SWRS061I, especialmente SPI, GDO e seção 27.1. https://www.ti.com/lit/ds/symlink/cc1101.pdf

[S3] sui77. rc-switch, README e fontes. https://github.com/sui77/rc-switch/blob/master/README.md — versão usada na bancada: 2.6.4.

[S4] LSatan. SmartRC-CC1101-Driver-Lib. https://github.com/LSatan/SmartRC-CC1101-Driver-Lib — código analisado para a bancada: v2.5.7, commit b8c6af4c7c2214cd77a4e9b2e2cb37b24b393605. A versão atual do repositório já tem API v3; não atualizar silenciosamente.

[S5] Espressif. ESP-Matter Introduction e Developing. https://docs.espressif.com/projects/esp-matter/en/latest/esp32/introduction.html e https://docs.espressif.com/projects/esp-matter/en/latest/esp32/developing.html

[S6] Espressif. Exemplo light_switch (README, app_main.cpp, app_driver.cpp), commit fixado no pacote. https://github.com/espressif/esp-matter/tree/b43e5a8808f6c3cafa33fd5bfa1576bf74dc2fb7/examples/light_switch

[S7] Mota, A.; Serôdio, C.; Valente, A. Matter Protocol Integration Using Espressif’s Solutions to Achieve Smart Home Interoperability. Electronics 2024, 13, 2217. https://doi.org/10.3390/electronics13112217 — artigo acessado em HTML.

[S8] TI. DN022, CC110x/CC111x OOK/ASK Register Settings. https://www.ti.com/lit/an/swra215e/swra215e.pdf

[S9] Silvan Chip. EV1527 OTP Encoder, datasheet, formato de saída. Cópia do documento do fabricante: https://www.alldatasheetcn.com/html-pdf/1138120/SILVAN/EV1527/507/2/EV1527.html

[S10] Espressif. ESP-IDF, RMT e SPI Master. https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/rmt.html e https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/spi_master.html — confirmar detalhes na versão IDF fixada antes da implementação RMT.

[S11] Espressif. ESP-Matter FAQ, commissioning on-network e diagnóstico. https://docs.espressif.com/projects/esp-matter/en/latest/esp32/faq.html

Fontes de software podem evoluir. Registrar hashes usados nos ensaios e não tratar resultados de outra versão como prova deste protótipo.
