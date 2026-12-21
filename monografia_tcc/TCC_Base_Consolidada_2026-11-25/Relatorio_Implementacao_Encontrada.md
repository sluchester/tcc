# Implementação encontrada — coleta de 25/11/2026

## Resultado e alcance

Foram recuperados os fontes locais de `rf_matter_switch`, `rf_target_led` e `light_switch`, os diagnósticos Arduino, o configurador USB e o pacote completo de fontes de métricas indicado pelo autor. Há artefatos preservados das três aplicações Matter cujos SHA256 completos dos ELF são iguais aos identificadores declarados nos respectivos `.bin` e começam pelos prefixos registrados em L2/L3/L4. Isso associa os artefatos locais às revisões de aplicação dos logs com muito mais precisão que o nome das pastas.

O gateway atual é a revisão sem os hooks da instrumentação posterior. A correção de `CommandPathParams` está no fonte local. O alvo local é byte a byte igual ao template de referência; seu log próprio acrescenta quatro registros `ACTUATE`. O diagnóstico SPI local contém alterações efetivas, e uma captura de tela registra o resumo de 1000 tentativas sem falhas. A sessão salva pelo configurador acrescenta evidência de comunicação com o ESP32 em 18/11, inclusive aprendizagem de B confirmada.

**Limite da identificação:** os fontes atuais são a melhor revisão recuperada associada a esses projetos e artefatos. Não há manifesto histórico de hashes de todos os fontes no instante da compilação. `compile_commands` e DWARF identificam os caminhos usados; DWARF 4 do objeto RF não contém checksums do texto. Portanto, a igualdade completa de cada fonte atual com os bytes compilados não foi certificada. Também não foi lida a flash das placas; o firmware atualmente residente nelas não foi confirmado.

A coleta foi inteiramente local: leitura de arquivos, hashes, inspeção de metadados, consultas Git com `--no-optional-locks` e leitura de DWARF. Não foram executados compiladores, preparadores, instaladores, testes dos projetos, comandos Matter ou ferramentas que abrissem portas seriais. Registros de flash/build/monitor incluídos são históricos já existentes.

## Como localizar as evidências

Caminhos relativos neste relatório referem-se à pasta da coleta. As linhas citadas em cópias de fontes/logs conservam a ordem e as quebras de linha dos originais. Consulte `Inventario_Arquivos.csv` para caminho absoluto, hash original, hash da cópia, mtime e redação. `Indice_Evidencias_Novas.csv` contém os eventos dos logs locais. Os anexos antigos permanecem em `documentacao_base/anexos/` e suas referências L1–L4 continuam válidas para os originais descritos no dossiê de entrada.

Identificadores adicionais:

| ID | Arquivo na coleta | Natureza |
|---|---|---|
| N1 | `logs_selecionados/rf_matter_switch/build/idf_py_stdout_output_31405` | Monitor histórico do gateway; 1666 linhas, múltiplos boots e conteúdo parcialmente corrompido |
| N2 | `logs_selecionados/gateway-sessao-teste1.txt` | Captura do configurador, 532 linhas, timestamps host com UTC−03:00 |
| N3 | `logs_selecionados/rf_target_led/build/idf_py_stdout_output_51045` | Monitor histórico do alvo; 527 linhas |
| N4 | `logs_selecionados/figura1-confirmacao-comunicacao-spi-cc1101.png` | Captura de tela SPI examinada visualmente; não fotografia da ligação |
| B1 | `referencias_sdk/Artefatos_Build.json` | Campos de app descriptor extraídos dos `.bin` existentes, SHA256 dos ELF/bin e tamanhos |
| D1 | `comparacoes/Comparacao_Versoes.csv` | 50 comparações entre referências e fontes locais: 42 iguais e oito diferentes |
| D2 | `comparacoes/Comparacao_ZIPs.csv` | Comparação das entradas dos três ZIPs de desenvolvimento conhecidos com as pastas extraídas |

Os quatro logs com os nomes originais L1–L4 não foram localizados como arquivos avulsos nas raízes examinadas. Seus índices e hashes anteriores foram preservados. **Todos os 46 requests de L4** encontram correspondência em N1 usando exchange, sessão e message ID (`Correlacao_L4_Log_Local.csv`). Isso demonstra sobreposição documental; não prova identidade byte a byte dos arquivos nem permite somar 46 novas tentativas.

## Revisões organizadas

| Rótulo documental | Fontes recuperados | Evidência e estado |
|---|---|---|
| V0 — diagnósticos | `fontes/diagnosticos_spi_rf/01_spi/` e `02_rf/` | SPI com resumo de execução em N4; binários PlatformIO existentes de ambos. Recepção RF corroborada pelo perfil e integração; captura RX original completa não localizada |
| V1 — Matter sem RF | `fontes/matter_sem_rf/` | ELF `a4304e382…`, compilado em 12/11 14:52:38; logs de monitor, build e flash históricos, além de L3 |
| V2 — RF→Matter | `fontes/gateway_funcional/` e `configuracoes/rf_matter_switch/` | ELF `2ea24693d…`, compilado em 17/11 22:32:43; N1, N2 e L4. Revisão local sem hooks de métricas; associação fonte/artefato com o limite descrito acima |
| Alvo de V1/V2 | `fontes/alvo_led/` e `configuracoes/rf_target_led/` | ELF `cded949ea…`, compilado em 17/11 17:15:35; L2 e N3; quatro ACTUATE do commissioner |
| V3 — configurador | `fontes/configurador_usb/` | Módulos iguais aos preservados como referência. N2 registra comandos e retornos reais em 18/11; comprovação parcial de uso, sem registrar a tela ou todos os estados da GUI |
| V4 — instrumentação | `fontes/instrumentacao_posterior/` | Fontes e validação host documentada em 19/11. Não integrada no gateway atual. Build e execução física dessa revisão não confirmados |

Esses rótulos não são tags Git e nenhuma tag foi criada. O backup `fontes/gateway_funcional/main/rf_adapter.cpp.bak` é idêntico ao overlay inicial ainda incompatível na construção de `CommandPathParams`. Ele **não** é a melhor V2 funcional: essa correção está somente no arquivo atual. Não foram localizadas pastas `backup_metricas_*` nos projetos examinados. Isso não prova que a instrumentação nunca tenha sido aplicada e depois removida.

## Identidade dos builds existentes

| Aplicação/pasta | SHA256 do ELF, também declarado no app descriptor | Compilação declarada |
|---|---|---|
| `light_switch` | `a4304e382e446e57770e43b4a3cb980f81edfa6c0192a4a169030d1f1532ba9c` | Nov 12 2026, 14:52:38 |
| `rf_target_led` | `cded949ea153d944ce22f5f32c0c478f67ae748d4d7771770053c68bf5fcb6e2` | Nov 17 2026, 17:15:35 |
| `rf_matter_switch` | `2ea24693d95d0a29d635d6e15b052dcf1bd02249399a29bc09cedd1f818d46ab` | Nov 17 2026, 22:32:43 |

Todos declaram `project_name=light_switch`, versão `1.0` e `idf_ver=v6.0.2-dirty`. O nome herdado não distingue as aplicações; os hashes distinguem. O `.bin` tem hash diferente do ELF: os três hashes próprios dos `.bin` estão em B1 e não foram confundidos com o identificador da aplicação. Os binários e objetos não foram incluídos no ZIP.

A extração leu o primeiro segmento do `.bin` existente, encontrou o magic `0xABCD5432` do app descriptor no offset 32 e leu os campos de versão, nome, hora, data, IDF e hash ELF. A igualdade com o SHA256 dos arquivos ELF foi verificada diretamente. Não houve execução de `esptool` nem geração de firmware. A data declarada é de compilação, sem fuso explícito, e não data cada ensaio.

Os `project_description.json` apontam para as três pastas corretas e `/home/luan.barros/esp-idf`. Foram copiadas apenas as entradas de `compile_commands.json` relativas a `main` em cada projeto; o arquivo completo não foi exportado. `referencias_sdk/DWARF_Gateway.json` documenta a presença de `rf_adapter.cpp`, `ev1527.hpp` e `rf_profile.h` no objeto do build.

## Fluxo final do gateway e verificações de V2

1. **Inicialização e endpoint.** `fontes/gateway_funcional/main/app_main.cpp:41` define `switch_endpoint_id`. O driver é iniciado antes da criação do nó. O endpoint é do tipo `on_off_light_switch` (`app_main.cpp:175`); seu ID é obtido em execução em `:182`, e não fixado no adaptador. Os registros da bancada identificam endpoint 1. Após `esp_matter::start()` e a verificação de sucesso, `rf_adapter_start()` é chamado em `:203`, antes da inicialização do console.
2. **Rádio.** `main/rf_adapter.cpp:61` inicializa SPI2 em modo 0 a **1 MHz**, com DMA desabilitado, MOSI23, MISO19, SCLK18, CS27 manual, GDO2/RX25 e GPIO26 como entrada/TX inativo. Timeout de CHIP_RDYn: 10 ms. Faz reset SRES, escreve 47 registradores do perfil, SCAL e SRX e verifica MARCSTATE 13. N1:138/142 e N2:137/142 registram PARTNUM=00, VERSION=14 hexadecimal e MARCSTATE=13.
3. **Captura.** ISR nas duas bordas do GPIO25 (`rf_adapter.cpp:86` e `:171`), registrando horário do timer, duração, sequência e nível anterior. Fila de 512 bordas e oito controles (`:169`); tarefa `rf_worker` com stack solicitada de 6144 bytes e prioridade 5 (`:177`). `lost_edges` conta falhas de inserção na fila, sem medir perda de RF no ar. Lacunas de sequência reiniciam decoder/filtro; amostras com idade maior que 500 ms são rejeitadas (`:147–149`).
4. **Decodificação.** `main/ev1527.hpp` é idêntico à referência. Perfil restrito a 24 bits, alto/baixo não invertido, 0=1T/3T, 1=3T/1T, sincronismo=1T/31T; tolerância de 40% nos símbolos e 25% no longo. São parâmetros de implementação, não tolerâncias medidas. `main/rf_profile.h:4` fixa T=333 µs, A=14363809 e B=14363810 e 47 registradores; é idêntico ao perfil gerado preservado e ao overlay local atualizado. O template inicial com `#error` está somente na documentação de referência.
5. **Pressão e rearme.** `PressGate` exige dois quadros iguais separados por menos de 300 ms. O mesmo código é suprimido até um intervalo de pelo menos 300 ms sem quadro aceito daquele fluxo. Código diferente reinicia a candidatura. Não existe bit de soltura; o silêncio é uma inferência. Não se deve prometer uma ação por pressão sob toda condição de interrupção de recepção.
6. **Tradução.** `matter_action()` (`rf_adapter.cpp:97`) constrói `CommandPathParams(0, 0, 0, 0, {})` em `:102`, escolhe OnOff e On/Off, obtém `ScopedChipStackLock` e chama `client::cluster_update(switch_endpoint_id,&req)` em `:106`. `DISPATCH` registra o retorno local; não é confirmação do LED. A relação é A→On, B→Off, sem Toggle.
7. **Binding e callback.** No SDK Espressif, `referencias_sdk/esp-matter/components/esp_matter/esp_matter_client.cpp:156` copia o request e notifica `Binding::Manager::NotifyBoundClusterChanged`. O callback em `:116` preenche o endpoint remoto a partir do binding e chama o callback do driver. O driver registra os callbacks em `fontes/gateway_funcional/main/app_driver.cpp:346`; o invoke em `:239` usa `client::interaction::invoke::send_request` em `:270`, com payload vazio para OnOff e callbacks de sucesso/falha em `:228`/`:234`. Esse arquivo é idêntico ao driver do exemplo oficial em HEAD: sua origem é o SDK, não um driver integralmente escrito para o TCC.
8. **Estado remoto.** O caminho RF não lê nem compara o estado remoto antes de transmitir. O exemplo mantém código condicional de subscription, mas isso não é condição para suprimir On/Off, e a opção não aparece habilitada no sdkconfig recuperado. A repetição de On mantém ligado pela semântica do comando; L4 já registra dois On sucessivos. Não atribuir o comportamento a uma comparação de estado inexistente nesse caminho.
9. **Persistência.** `rf_adapter.cpp:125–129` começa com os defaults do perfil e tenta ler `rf_map/a` e `rf_map/b` por `nvs_get_u32`. Chave ausente conserva o default. `learn a|b` abre 30 s; o filtro precede a gravação. Zero e duplicação A/B são rejeitados; `nvs_set_u32` e `nvs_commit` aparecem em `:162`, antes de `LEARN_SAVED` (`:163`). `clear` grava **zeros**, faz commit e reinicia aprendizagem/filtro (`:136`); não remove as chaves. Um reset normal recarrega os valores persistidos; reset de fábrica pode apagar NVS e retornar aos defaults. O botão de reset de fábrica e seu componente são herdados do exemplo. A sequência física completa de persistência ainda tem lacunas.
10. **Transmissão RF.** Não há fluxo Matter→RF no gateway atual; GPIO26 permanece entrada. `txa` e `txb` existem apenas no diagnóstico Arduino. A recepção por um equipamento externo desses comandos TX não foi confirmada.

## Comparação com as referências e preparadores

Os diffs compartilháveis estão em `comparacoes/`. Os hashes de igualdade/diferença foram calculados sobre os **originais**, antes de redação.

| Comparação | Resultado material |
|---|---|
| SPI local × referência/ZIP | Clock alterado de 1 MHz para **100 kHz** nos dois pontos SPI. Leitura e escrita separadas e impressão das primeiras dez tentativas. `01_spi/platformio.ini` acrescenta `monitor_speed=115200` |
| RF Arduino local × referência/ZIP | `02_rf/src/main.cpp` e `platformio.ini` idênticos |
| Overlay local × referência/ZIP | `rf_profile.h` substituído pelo perfil gerado real; `rf_adapter.cpp`, `.h` e decoder conservam a base inicial |
| Gateway × overlay local | Única diferença de `rf_adapter.cpp`: construção explícita de `CommandPathParams`. `.bak` é idêntico ao overlay anterior à correção |
| Gateway × `light_switch` local | `app_main.cpp` acrescenta include do adaptador e a chamada após Matter start. Driver, app_priv, CMake, manifesto, sdkconfig, partições e lock são idênticos |
| `prepare_target.py` local × referência/ZIP | Acrescenta cópia de `light_switch/main/idf_component.yml` depois de recriar `main`; manifesto efetivamente presente no alvo |
| `prepare_matter.py` local × referência/ZIP | Idêntico: continua excluindo sdkconfig/lock, escrevendo partição única e desabilitando OTA nos defaults. O projeto final usa configuração e partições do exemplo funcional; a alteração foi materializada no projeto, sem correção equivalente recuperada nesse preparador |
| Alvo × template `04_target_led/app_main.cpp` | Idêntico |
| Configurador local × referência | Módulos e testes comparados idênticos |
| Configurador do pacote de métricas × configurador anterior | Protocolo e transporte iguais; `configurador.py` acrescenta integração do painel. Módulos `metricas.py` e `painel_ensaios.py` são adicionais |

Os ZIPs não foram executados, extraídos para os projetos nem incluídos de forma bruta. Os quatro desvios do ZIP de diagnósticos são exatamente SPI ini/cpp, perfil e `prepare_target.py`. As entradas dos ZIPs do configurador e métricas coincidem com os arquivos correspondentes das pastas locais. Timestamp de entrada ZIP não tem fuso e não foi usado para datar execução.

## Alvo e configurações efetivas

`fontes/alvo_led/main/app_main.cpp:24` configura GPIO21 como saída e inicialmente o coloca em zero. O nó cria `on_off_light` (`:27–29`); o endpoint é obtido dinamicamente. O callback (`:12–18`) atua em PRE_UPDATE somente para endpoint/cluster/atributo OnOff corretos, aplica `v->val.b` e registra `ACTUATE` com `esp_timer_get_time()`. Após `esp_matter::start()`, lê o atributo sob lock e reaplica a saída (`:31–37`). O timer é relativo ao boot; não é horário civil sincronizado.

N3:403,429,459,485 registra On, Off, On, Off. Os requests próximos identificam remetente **0x1B669**, o commissioner, não 0x7283 (gateway): exemplos N3:398 e :454. Isso confirma a execução do caminho de aplicação/GPIO do alvo em comandos diretos. Não documenta LED observado em cada pressão RF nem sincroniza os relógios de gateway e alvo para medir latência ponta a ponta. Nenhuma foto da montagem elétrica foi recuperada nesta busca.

As configurações ativas encontradas são ESP32 clássico, flash de 4 MB, console CHIP habilitado, tabela customizada `partitions.csv`, offset `0xC000`. Gateway e `light_switch` têm OTA requestor habilitado; alvo o tem desabilitado. SNTP não está habilitado. A opção genérica `ESP_MATTER_ENABLE_OPENTHREAD` presente no SDK não demonstra Thread em operação no ESP32 clássico; os logs operacionais usam IP/Wi-Fi.

`configuracoes/Particoes_Build_Decodificadas.json` confirma, pela tabela binária já gerada:

| Papel | Layout |
|---|---|
| Gateway e light_switch | esp_secure_cert 0xD000/0x2000; nvs 0x10000/0xC000; nvs_keys 0x1C000/0x1000; otadata 0x1D000/0x2000; phy_init 0x1F000/0x1000; ota_0 0x20000/0x1E0000; ota_1 0x200000/0x1E0000; fctry 0x3E0000/0x6000 |
| Alvo | nvs 0xD000/0x6000; phy_init 0x13000/0x1000; factory 0x20000/0x3E0000 |

Os nomes `nvs_keys`/`esp_secure_cert` descrevem partições; nenhum conteúdo dessas partições foi lido ou copiado. O BSP do gateway preserva botão GPIO0 e LED do BSP em GPIO0 na configuração. O LED do alvo usa GPIO21 explicitamente no fonte, independentemente desse default herdado. Resistor de 330 Ω e orientação física são informações do plano inicial, não confirmadas por fotografia nesta coleta.

Os manifests/lock recuperados identificam dependências upstream, entre elas ESP-IDF 6.0.2, esp_bsp_devkit 3.0.3, button 4.2.3, led_strip 3.1.1 e led_indicator 2.0.2. Os diretórios `managed_components` não foram copiados. O diagnóstico fixa plataforma espressif32 6.9.0, rc-switch 2.6.4 e SmartRC no commit `b8c6af4c7c2214cd77a4e9b2e2cb37b24b393605`; os metadados instalados selecionados estão em `referencias_sdk/platformio/`. Não atribuir esses componentes à autoria do TCC.

## Registros SPI, RF, cadastro e configurador recuperados

**SPI (N4).** A captura mostra PARTNUM=0x00, VERSION=0x14, os dez primeiros readbacks alternando 0x5A/0xA5 com resultado OK e o resumo `SPI_TEST,attempts=1000,failures=0`. Agora é possível citar esse resultado como saída visível registrada, sem afirmar que os 1000 readbacks individuais estão presentes. O relógio da tela mostra “3 de nov 15:39”, sem ano ou fuso; o mtime da imagem é documentado separadamente no inventário. Não se atribuiu automaticamente 03/11/2026 como data certificada. A imagem é compatível com as novas mensagens do fonte local a 100 kHz; sem hash embutido do firmware, não se certifica correspondência integral da imagem ao fonte atual. O log inicial de readback incorreto não foi localizado.

**RF.** `teste1-bancada.log` existe, mas tem **zero bytes**. `docs/trials.csv` contém apenas o cabeçalho; não é planilha de resultados. A captura temporal RX completa que originou o perfil não foi localizada. Conservou-se o extrato de três linhas R1 e o perfil idêntico encontrado no gateway. Não foram criadas amostras substitutas.

**Cadastro (N1).** Há `clear` em :1432 e resposta `Done`, seguidos por trecho de boot, parcialmente corrompido (:1437–1472). `Done` só confirma aceitação do comando no console, pois a operação NVS é processada pela tarefa. A seguir aparecem `LEARN_SAVED,a,14363809` (:1632) e `LEARN_SAVED,b,14363810` (:1643), e Off com callback de sucesso (:1653–1660). O fonte registra LEARN_SAVED somente após commit: essa confirmação é mais forte que Done. Faltam status com zeros imediatamente após clear e depois de reset, tentativa física sem atuação e aprendizagem com código diferente do default. Não se certifica persistência completa pela mera repetição de A/B iguais aos defaults.

**Configurador (N2).** O cabeçalho identifica o Configurador USB; o formato de timestamps e `[COMPUTADOR → ESP32]` corresponde a `fontes/configurador_usb/configurador.py:138` e `:177`. Às 20:33:41 inicia aprendizagem de A (:404–409), mas a linha subsequente é truncada (:410): LEARN_SAVED de A não está confirmado nesse arquivo. B tem pedido em :411, PRESS em :416 e LEARN_SAVED em :417, às 20:34:26.215−03:00. Status em :422/:428 devolve A/B. Pedidos On/Off aparecem em :430/:442, com dispatches em :437/:449 e respostas/callbacks nos blocos próximos. Há ainda PRESS e invokes posteriores. Os horários são do computador na captura, e não medição de latência física.

Esse conjunto reduz a antiga lacuna “nenhuma evidência de uso físico da GUI”: há captura declarada do configurador com comandos e respostas do dispositivo, coerente com o logger do programa. A abertura visual da janela, o caminho de cada botão/callback da interface, a confirmação visual apresentada ao usuário, exclusão pela GUI e todas as operações não estão integralmente documentados. A atribuição ao programa resulta dessa concordância de formato e localização, e não de inspeção contemporânea da tela. A validação host de 15 testes é apenas o registro da entrega, não testes refeitos nesta coleta.

## Instrumentação posterior e comparação com o projeto/ESP-IDF

`fontes/instrumentacao_posterior/` preserva `rf_metrics.cpp/.h`, `rf_metrics_core.hpp`, adaptador instrumentado, instalador/restaurador, testes e GUI/painel. A validação de 19/11 declara núcleo C++ e 14 testes Python, mais os 15 anteriores do configurador, e explicita que faltavam toolchain/build físico/GUI visual. Esses resultados são documentados pela entrega; não foram reproduzidos aqui.

O adaptador instrumentado acrescenta `rf_metrics_init`, `rf_metrics_poll`, timestamp de reconhecimento, encaminhamento por `rf_metrics_action` e bloqueio de operações concorrentes. O instalador injeta no driver `if (rf_metrics_invoke(peer_device, req_handle)) return;`. Nenhum desses hooks está no gateway atual; `main/rf_metrics.*` e `rf_metrics_core.hpp` também não estão presentes ali. Driver e CMake do gateway continuam iguais ao exemplo oficial. Não há evidência de dados `METRIC_ROW` em execução nos logs recuperados.

O instalador local **continua** exigindo por regex `SRC_DIRS\s+"\."` em `tools/instalar_metricas.py`, enquanto o CMake real define `SRC_DIRS_LIST` e passa `${SRC_DIRS_LIST}`. A correção posterior do reconhecimento não foi localizada. A incompatibilidade é verificável por inspeção, sem rodar o instalador. Não se executou sequer `--apply` ou restauração.

O núcleo declara 256 registros, limite de oito pendências e timeout de oito segundos. Seus tempos começam no reconhecimento dentro do software e terminam em etapas locais/callback Matter. Não medem automaticamente o instante físico da pressão nem o acendimento do LED, e não recuperam retroativamente 150 ensaios. A revisão está separada de V2 no pacote.

No ESP-IDF, o diff de arquivos rastreados é apenas `export.sh`; não foi encontrada integração de métricas nessa alteração. No esp-matter, os projetos RF são diretórios não rastreados; no conteúdo rastreado do SDK principal não há patch do driver de métricas. Mudanças existentes nos submódulos são descritas abaixo. Não foi presumido que o histórico Git do SDK versiona os fontes autorais não rastreados.

## Ambiente, submódulos e evidências de build

| Repositório | HEAD atual | Estado relevante |
|---|---|---|
| ESP-IDF | `7101770dc6db2667b3c477cc31365dd1acd6db4e` | `v6.0.2-dirty`; `export.sh` alterado |
| esp-matter | `b43e5a8808f6c3cafa33fd5bfa1576bf74dc2fb7` | HEAD igual à referência; submódulo CHIP modificado; rf_matter_switch e rf_target_led não rastreados |
| connectedhomeip | `99a81bd32986c5292b0b1c9245c8e247c2ad717d` | HEAD igual à referência; constraints e submódulos com modificações locais |

Consultas, saídas e histórico filtrado do exemplo estão em `referencias_sdk/Consultas_Git.json`. Datas dos commits são de repositório e não datam os testes. As alterações recuperadas são:

- `esp-idf_export.diff`: substituições de atribuições shell por formas com `set` dentro de `export.sh`, preservando outras estruturas POSIX/Bash. Isso documenta uma tentativa local relacionada a Fish; não prova que o script ficou válido no Fish ou Bash. `export.fish` existe e foi coletado como referência. Não foi localizado um registro inequívoco do comando/wrapper de ativação que efetivamente funcionou. Nenhum export foi executado nem ambiente foi exportado para o pacote.
- `connectedhomeip_constraints.diff`: `typing-extensions==4.8.0` passou a `typing-extensions>=4.8,<5`. O backup `.bak` coincide textualmente com HEAD nesse arquivo. Não há diff local de `attrs` recuperado.
- `nlassert` HEAD `c5892c5ae43830f939ed660ff8ac5f1b91d336d3` e `nlio`: o status mostra muitas exclusões no índice e diretório `include/` não rastreado. Os headers existem no disco; foram copiados seletivamente com origem upstream e hashes. Esse estado é compatível com recuperação parcial dos includes, mas não reconstrói o comando nem sua data. Não foi corrigido nesta coleta.
- Outros submódulos marcados modificados em connectedhomeip: m5stack-tft e amazon-kinesis-video-streams-webrtc-sdk-c, além de nlassert/nlio. Não se atribuiu a eles uma função na solução RF sem evidência; suas árvores não foram exportadas.
- `out/host/args.gn`: `chip_inet_config_enable_ipv4=false`, `chip_crypto="boringssl"`, `treat_warnings_as_errors=false`. `chip-tool` e `chip-cert` existem, com tamanhos/hashes em `Artefatos_Adicionais.json`. Entradas selecionadas de `.ninja_log` para esses targets estão em `Host_Ninja_Selecao.json`; log final integral do console host não foi localizado. Os executáveis não foram iniciados nem incluídos.

Nos logs já existentes, o alvo apresenta falha de resolução de `button` exigido por `app_reset` (`logs_selecionados/rf_target_led/build/idf_py_stderr_output_37991:24–26`), coerente com a ausência inicial de dependências/manifesto. Depois, o manifesto está presente, o build gera a imagem (`idf_py_stdout_output_41737:2404`) e o flash histórico termina com verificação de hash (`idf_py_stdout_output_51028:115`). Isso registra o antes/depois, sem provar que a cópia do manifesto foi a única alteração causal.

No gateway, há geração de imagem em `idf_py_stdout_output_21041:2414`, registro de `ninja size` e tamanho total de imagem de 1.581.599 bytes em `idf_py_stderr_output_30608:2`; o `.bin` tem 1.581.712 bytes. O flash histórico registra verificação de hash em `idf_py_stdout_output_31085:126`. A falha de link CHIP e o comando fullclean narrados no dossiê anterior não foram localizados como log bruto nessa pasta; o build posterior e o artefato são evidência independente do resultado final, sem certificar a causa ou a execução exata do fullclean.

## Lacunas e cuidados de interpretação

A coleta resolve as prioridades de recuperação dos fontes finais, perfil, manifesto do alvo, configuração/partições reais, hashes completos de aplicação, diff de typing-extensions e separação da instrumentação. Acrescenta a saída SPI visual, ACTUATE no alvo, recadastro em N1 e sessão do configurador datada em N2.

Permanecem sem confirmação: histórico integral das conversas desde 30/10; primeira verificação isolada da placa; log inicial de SPI incorreto; captura RX temporal original; foto/identificação física completa; sequência integral de persistência; comandos Fish efetivamente usados; log de falha de link/fullclean; correção/aplicação/build físico das métricas; resultados individuais por distância. O PDF atual `monografia(1).pdf` não foi localizado nas raízes examinadas e não foi reanalisado nesta coleta; a relação com suas seções permanece a análise do dossiê de entrada.

As 150 tentativas continuam resultado agregado informado pelo autor. `trials.csv` vazio não fornece denominador, e os 46 requests de L4 sobrepostos a N1 não são uma nova campanha. ACTUATE é registro da aplicação após chamada GPIO, sem medição elétrica ou óptica independente. Mtime, data de commit, data ZIP e Compile time são mantidos separados de timestamps host e observação física.

## Integridade e revisão para compartilhamento

A pasta do commissioner `/home/luan.barros/esp/chip-tool-tcc` existe; apenas sua existência foi verificada. Seu conteúdo não foi enumerado, lido ou copiado. Não foram coletados NVS, certificados operacionais, chaves, armazenamento de fabric, históricos pessoais, variáveis de ambiente, ambientes Python, SDK completo ou binários.

Fontes e configurações foram revisados por conteúdo; os logs foram inspecionados por categorias e pelos trechos usados. Foram retirados campos de SSID/senha, PIN/códigos de pareamento/QR e dados de comissionamento de exemplo quando presentes; a captura SPI foi revista visualmente. Redações preservam as linhas e estão listadas em `Revisao_Redacoes.json`; hashes das cópias diferem dos originais quando houve redação. Essa revisão não é garantia automática de remoção de todo segredo em texto corrompido. Não foram reparadas linhas truncadas.

A documentação original permanece separada em `documentacao_base/`. Seu manifesto antigo descreve os bytes de entrada e pode divergir das cópias revistas; o manifesto aplicável à entrega é o novo `Manifesto_SHA256.csv`. A conferência do pacote original, antes das cópias, verificou 48 entradas sem divergência (`Integridade_Pacote_Entrada.json`). O relatório de conferência final registra rehash dos originais selecionados, preservação de linhas, manifesto e integridade do ZIP.
