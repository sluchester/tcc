# Instruções para o Codex — coleta documental da implementação do TCC

**Projeto:** TCC – Gateway Matter 433 MHz, Luan de Barros Conceição.  
**Data do roteiro:** 24/11/2026.  
**Finalidade:** recuperar a implementação que funcionou, suas revisões e evidências, para completar a cronologia desde 30/10/2026 e redigir metodologia/desenvolvimento.

## Como usar este arquivo

Abra o Codex no computador em que estão ESP-IDF, esp-matter e os códigos de bancada. Disponibilize este Markdown e, se possível, o dossiê `Cronologia_Tecnica_Desenvolvimento_TCC_2026-11-24.md`. Envie ao Codex:

> Leia integralmente o arquivo `Instrucoes_Codex_Coleta_TCC_2026-11-24.md` e execute a coleta documental descrita. Preserve a montagem e os projetos funcionais. Trabalhe em uma nova pasta de saída, identifique o que encontrou e registre as ausências. Não compile, não grave firmware e não altere configurações dos dispositivos. Ao final, entregue o relatório, o inventário e um ZIP revisado sem segredos.

Não é preciso fornecer a pasta inteira do SDK à conversa. O material de retorno deve selecionar os fontes próprios, as configurações pertinentes, os registros e as diferenças relevantes.

## 1. Objetivo e regras da coleta

O objetivo é identificar arquivos e evidências existentes. Não implementar recursos, corrigir o firmware, recriar resultados nem gerar novos ensaios físicos.

Regras de execução:

1. Ler fontes e metadados sem modificar os projetos originais. Criar somente a nova pasta de coleta e seus relatórios/cópias.
2. Não executar `idf.py build`, `fullclean`, `set-target`, `flash`, `erase-flash`, monitor serial, PlatformIO upload, comandos Matter, `clear`, `learn`, reset ou comissionamento. Não abrir a porta USB: a coleta não deve afetar o estado da placa.
3. Não instalar dependências, atualizar SDK, alterar submódulos, fazer checkout/reset/restore, aplicar patches ou mudar a configuração Git. Se disponível, usar `git --no-optional-locks` nas consultas.
4. Não copiar ambientes Python, toolchains, SDK completo, diretórios `.git`, caches, binários volumosos ou `managed_components` inteiros. Componentes próprios devem ser identificados e coletados seletivamente.
5. Não exportar variáveis de ambiente, históricos de terminal completos ou armazenamento do commissioner. Não incluir senhas Wi-Fi, tokens, PINs de comissionamento, QR codes, chaves privadas, chaves de grupo/fabric ou credenciais.
6. Preservar o conteúdo e a ordem das linhas nos originais. Nas cópias compartilháveis, substituir somente campos sensíveis por marcadores, mantendo a quantidade de linhas. Registrar que houve redação e que o hash da cópia difere do original.
7. Data de modificação, data Git e `Compile time` não equivalem a data de execução física. Identificar a natureza de cada carimbo.
8. Código existente não é código validado. Diferenciar: fonte encontrado, build registrado, execução registrada, observação física relatada e ausência de confirmação.
9. Não preencher datas ausentes, parâmetros de montagem, saídas de console ou tentativas individuais. Registrar explicitamente “não localizado” ou “não confirmado”.

O computador usa openSUSE e terminal Fish. Scripts e comandos fornecidos ao autor devem ser compatíveis com o shell utilizado; evitar blocos Bash apresentados como se fossem comandos Fish. Um script Python salvo em arquivo pode ser executado por `python3 nome.py` sem ativar ambientes.

## 2. Pastas prioritárias

Começar pelos caminhos conhecidos, sem varrer todo o computador. As variantes e nomes extraídos devem ser confirmados no sistema local.

| Prioridade | Local | O que localizar |
|---|---|---|
| 1 | `/home/luan.barros/esp/esp-matter/examples/rf_matter_switch` | Projeto integrado que funcionou e possíveis revisões instrumentadas |
| 1 | `/home/luan.barros/esp/esp-matter/examples/rf_target_led` | Firmware final do segundo ESP32 |
| 1 | `/home/luan.barros/esp/esp-matter/examples/light_switch` | Exemplo original/local usado antes do overlay e arquivos reaproveitados |
| 2 | `/home/luan.barros/Downloads/Gateway_EV1527_Matter_Codigos/gateway_ev1527` | Diagnósticos SPI/RF, perfil, preparadores e eventuais correções |
| 2 | `/home/luan.barros/Downloads` | ZIPs e pastas equivalentes, `configurador_usb`, `metricas_gateway`, logs e perfis |
| 3 | `/home/luan.barros/esp-idf` | Versão/hash, alterações pertinentes e informações de configuração |
| 3 | `/home/luan.barros/esp/esp-matter/connectedhomeip/connectedhomeip` | Versão/hash, mudanças locais e configuração host GN |
| 4 | Diretório do projeto no VS Code/PlatformIO, se diferente | Primeiros testes da placa e versões anteriores de SPI/RF |
| 4 | Pasta de exportação ChatGPT fornecida pelo autor | Mensagens e datas desde 30/10 relacionadas ao projeto |

Se uma pasta não existir, procurar nomes equivalentes dentro das raízes conhecidas com `rg --files`, excluindo builds/caches. Se precisar ampliar a busca para outra raiz, relatar a lacuna antes de uma varredura abrangente de dados pessoais.

**Não coletar o conteúdo de `/home/luan.barros/esp/chip-tool-tcc`.** Essa pasta pode conter material operacional de segurança. Basta registrar sua existência e o fato de ter sido usada pelo commissioner, se comprovado pelos logs.

## 3. Coletar o gateway final e separar versões

Em `rf_matter_switch`, priorizar:

```text
main/app_main.cpp
main/app_driver.cpp
main/app_priv.h
main/rf_adapter.cpp
main/rf_adapter.h
main/ev1527.hpp
main/rf_profile.h
main/CMakeLists.txt
main/idf_component.yml
main/Kconfig.projbuild, se existir
CMakeLists.txt
sdkconfig
sdkconfig.defaults e variantes relevantes
sdkconfig.old, quando necessário à comparação
partitions.csv ou arquivo efetivamente selecionado
dependencies.lock
README/VALIDACAO e anotações próprias
```

Seguir includes locais e componentes autorais referenciados por esses arquivos. Não supor que toda biblioteca incluída foi escrita pelo autor; identificar origem e versão.

Procurar backups do instalador de métricas e cópias anteriores de `app_driver.cpp` e `rf_adapter.cpp`. Confirmar o nome real das pastas de backup; não assumir um padrão único. Separar pelo menos:

- **V0:** diagnóstico Arduino de SPI/RF;
- **V1:** Matter sem RF, com binding e alvo funcional;
- **V2:** RF→Matter funcional anterior à instrumentação;
- **V3:** configurador USB;
- **V4:** instrumentação adicional, aplicada ou não, com seu estado de validação.

Esses rótulos são de organização documental, não tags Git existentes. Não criá-las no repositório.

Verificações específicas da V2:

1. Como `rf_adapter_start()` é chamado e em que momento da inicialização?
2. Qual o tipo de endpoint e seu ID? Onde está `switch_endpoint_id`?
3. Qual a forma final da construção de `CommandPathParams`? O pacote inicial tinha uma inicialização incompatível posteriormente corrigida.
4. A solicitação usa `client::cluster_update`? Como o driver chega ao destino por binding e registra o callback?
5. Quais GPIOs, clock SPI, valores RF, tolerâncias, tamanhos de fila e prioridades estão efetivamente no fonte?
6. Qual a regra de repetição e de rearme? Há realmente consulta/comparação do estado remoto ou apenas comandos On/Off?
7. Quais chaves NVS e defaults são utilizados? `clear` grava zero ou remove as chaves? Qual o efeito de reset?
8. Há caminhos TX integrados ou somente comandos de diagnóstico separados?
9. Há instrumentação adicional no arquivo atual? Caso sim, qual backup mais próximo da versão funcional de L4?

Não declarar que o fonte local corresponde exatamente ao firmware do log apenas porque o nome do projeto coincide. Comparar hashes disponíveis, data de compilação, configurações e histórico de alterações; se faltarem dados, explicar o limite.

## 4. Coletar o alvo e as correções dos preparadores

Recuperar os mesmos arquivos de configuração pertinentes de `rf_target_led`, incluindo `main/app_main.cpp`, CMake e manifesto. Verificar:

- GPIO e lógica de acionamento do LED;
- tipo do endpoint e callback de atributos;
- presença de `ACTUATE` e como o horário é obtido;
- estado aplicado na inicialização;
- layout de partições e recursos habilitados;
- diferenças em relação a `04_target_led/app_main.cpp` do pacote inicial.

Em `tools/prepare_target.py`, conferir a correção de preservação do manifesto `idf_component.yml`. Em `tools/prepare_matter.py`, conferir o tratamento de `sdkconfig` e partições. O pacote inicial gerava configurações próprias, enquanto o histórico informa reaproveitamento da configuração que já funcionava.

## 5. Recuperar os testes da placa, CC1101 e perfil

Localizar `01_spi`, `02_rf`, projetos/sketches anteriores e logs relacionados. Coletar:

- fonte da primeira verificação da placa e log, se existirem;
- `platformio.ini`, bibliotecas fixadas e metadados já gerados;
- fonte SPI com teste de escrita/leitura e resultado após correção da pinagem;
- log inicial com readback incorreto, se preservado;
- captura completa `RX`, registros `SAVED` e dump `REGS`;
- perfil gerado final e versão do gerador;
- desenho ou foto existente da ligação física com identificação dos sinais.

Valores de referência recuperados, a conferir nos arquivos:

```text
SCLK=GPIO18  MISO=GPIO19  MOSI=GPIO23  CSN=GPIO27
GDO2/RX=GPIO25  GDO0=GPIO26
A=14363809 (0xDB2CA1), B=14363810 (0xDB2CA2)
24 bits; formato rc-switch 1; tempo-base preservado 333 us
```

O teste SPI foi projetado com 1000 escritas/leituras do ADDR 0x09 alternando 0x5A/0xA5. Só afirmar “1000 ciclos sem falhas” se a saída real estiver disponível. Uma especificação de teste no código não prova que ele passou.

Identificar a origem do perfil completo. O arquivo `research/captura_rf_bancada.log` disponível nesta análise é apenas um extrato de três linhas; buscar a captura original no computador do autor. Não gerar novas linhas `RX` para preencher essa lacuna.

## 6. Ambiente e build: somente informações já existentes

Recuperar hashes de `HEAD`, descrição da versão, estado de modificações e submódulos relevantes de ESP-IDF, esp-matter e connectedhomeip. Registrar os comandos consultados e suas saídas pertinentes. Para histórico Git, filtrar commits relevantes ao projeto; datas de commits não datam automaticamente os ensaios.

Referências de comparação:

```text
ESP-IDF de referência: v6.0.2; logs: v6.0.2-dirty
esp-matter: b43e5a8808f6c3cafa33fd5bfa1576bf74dc2fb7
connectedhomeip: 99a81bd32986c5292b0b1c9245c8e247c2ad717d
```

Procurar os arquivos e registros já existentes que esclareçam:

- exportação do ambiente no Fish e uso de `export.fish`/wrapper Bash;
- mudanças locais de restrições Python, especialmente `typing-extensions`;
- recuperação de includes de `nlassert`/`nlio`, quando documentada;
- `out/host/args.gn` e log final de `chip-tool`/`chip-cert`;
- erro de build/link do gateway e build bem-sucedido após fullclean;
- erro de instalação de métricas e eventual correção posterior do reconhecimento de `SRC_DIRS ${SRC_DIRS_LIST}`.

Em `build/`, selecionar apenas metadados úteis já existentes: `project_description.json`, `CMakeCache.txt` pertinente, `flasher_args.json`, `size.json` se existir e logs de `idf.py`. Revisar dados sensíveis e caminhos antes de compartilhar. Não copiar `compile_commands.json` inteiro sem necessidade, nem arquivos de objetos e bibliotecas.

Binários `.elf`/`.bin` existentes podem ter tamanho e SHA256 registrados sem serem incluídos. Não reconstruir os binários para tentar recuperar uma revisão anterior. Os prefixos ELF preservados nos logs são:

| Papel provável | Prefixo do log | Compilação registrada |
|---|---|---|
| Gateway Matter anterior à RF | a4304e382... | 12/11/2026 14:52:38 |
| Alvo LED | cded949ea... | 17/11/2026 17:15:35 |
| Gateway RF funcional | 2ea24693d... | 17/11/2026 22:32:43 |

Os prefixos não são hashes completos. Quando disponível, obter também o hash ELF declarado nos metadados de app já gerados. Não confundir esse identificador com o hash SHA256 do arquivo `.bin`, nem atribuir igualdade de revisão só pela data.

## 7. Logs, cadastro e histórico das conversas

Os quatro logs já analisados são:

```text
logs-comissionamento-matter(1).txt
logs-comissionamento-esp2-led.txt
logs-comissionamento2-esp-led-onoff-completo-total.txt
logs-controle-esp-matter-funcional.txt
```

Se houver outras versões, comparar hashes e registrar se são duplicatas, extratos ou capturas diferentes. Buscar registros já existentes de:

- `PARTNUM`, `VERSION`, `SPI_TEST`, `RX`, `SAVED`, `REGS`;
- `LEARN_SAVED`, `STATUS`, `clear` e reinicialização;
- `PRESS`, `DISPATCH`, respostas On/Off e observação do alvo;
- ACL, binding, comissionamento e respectivas leituras de confirmação;
- testes por distância com contagem contemporânea de tentativas.

Não inferir quantidade de pressões a partir de quadros repetidos. Não interpretar retransmissões como novas tentativas. O log funcional já fornecido contém 46 exchanges com sucesso, dos quais seis têm origem explícita em console, 13 têm PRESS íntegro e 27 têm origem não reconstruída com segurança. As 150 tentativas por distância são contagens informadas pelo autor, não 150 linhas presentes nesse log.

Caso uma exportação do ChatGPT esteja disponível, analisar as conversas do projeto a partir de 30/10/2026 e recuperar cada interação pertinente, incluindo mensagens do usuário e do assistente. Para cada uma, registrar:

```text
data/hora original e fuso, quando disponíveis
ID/título da conversa e identificador da mensagem
autor da mensagem
problema ou solicitação
código/anexo/revisão mencionado
ação proposta
ação cuja execução foi confirmada pelo usuário
trecho curto da confirmação ou do log
importância técnica para o próximo marco
arquivo e localização da evidência
lacunas ou contradições
```

Se a exportação tiver ramificações/edições, preservar essa informação; não tratar todas as mensagens alternativas como uma única sequência executada. Converter horários para São Paulo mantendo o timestamp original. Se não houver exportação, entregar a coleta de fontes normalmente e registrar a ausência do histórico integral como lacuna.

## 8. Relatórios e estrutura de saída

Criar uma nova pasta com nome único, por exemplo `~/Documents/TCC_Coleta_Implementacao_2026-11-24`. Se já existir, usar sufixo; não sobrescrever uma coleta anterior.

Entregar:

```text
README_COLETA.md
Relatorio_Implementacao_Encontrada.md
Cronologia_Interacoes_Recuperadas.csv
Inventario_Arquivos.csv
Manifesto_SHA256.csv
Pendencias_Documentais.md
fontes/gateway_funcional/
fontes/alvo_led/
fontes/diagnosticos_spi_rf/
fontes/configurador_usb/
fontes/instrumentacao_posterior/   # separada e com estado explícito
configuracoes/                    # cópias revisadas sem segredos
logs_selecionados/                # cópias revisadas e com linhas preservadas
referencias_sdk/                  # trechos pertinentes, hash e caminho original
```

Campos mínimos do inventário:

```text
caminho_original, caminho_na_coleta, papel, tamanho_bytes,
sha256_original, sha256_copia, mtime_original, origem_da_data,
revisao_git_quando_disponivel, categoria_de_validacao,
evidencia_de_execucao, houve_redacao, observacoes
```

O relatório deve apresentar o fluxo completo da implementação encontrada, funções e símbolos com arquivo/linha, diferenças entre pacote inicial e revisão local, configuração real e fonte de cada afirmação. Responder às verificações das seções 3–6 e às lacunas do dossiê, sem preencher o que não foi encontrado.

Separar o código essencial das referências SDK. Se copiar trechos de bibliotecas, identificar repositório, revisão, arquivo e origem. Não apresentar código da Espressif ou de bibliotecas como autoria própria do TCC.

## 9. Conferência antes da entrega

Antes de gerar o ZIP, conferir que:

- os projetos originais permanecem sem alterações causadas pela coleta;
- a V2 funcional está separada da V4 instrumentada, ou sua ausência está declarada;
- nenhum resultado foi criado a partir de suposição;
- originais e cópias têm hashes distintos quando houve redação;
- os logs selecionados preservam referência de linha e não contêm segredos;
- os arquivos de configuração foram revisados por conteúdo, não apenas por nome;
- KVS do commissioner, NVS bruta, chaves, senhas e históricos pessoais não estão no pacote;
- a cronologia distingue mensagem proposta, execução confirmada e evidência física;
- arquivos ausentes aparecem em `Pendencias_Documentais.md`;
- o ZIP abre e contém somente os materiais selecionados.

Não declarar que uma busca automática garante remoção de todos os segredos. Explicar quais tipos foram revisados e registrar qualquer arquivo que precisou ser omitido. Se faltar autorização ou informação para uma parte, concluir as partes independentes da coleta e relatar a pendência concreta.

Na resposta ao autor, indicar o caminho absoluto do ZIP, os principais fontes recuperados, quais revisões têm evidência de funcionamento e o que ainda falta para completar a cronologia desde 30/10. Não devolver apenas uma lista genérica de arquivos.
