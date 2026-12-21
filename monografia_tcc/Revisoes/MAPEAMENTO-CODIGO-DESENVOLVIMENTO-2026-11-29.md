# Mapeamento técnico do capítulo Desenvolvimento

Este mapeamento parte do trecho que começava na linha 55 de `capitulos/desenvolvimento.tex` em 29/11/2026. A redação foi incorporada ao capítulo. Os intervalos abaixo se referem às linhas dos fontes recuperados em `TCC_Base_Consolidada_2026-11-25/fontes/`; cópias documentais idênticas, usadas pelo LaTeX, estão em `codigos/revisao_recuperada/`.

| Sequência no capítulo | Fonte e linhas exibidas | Função explicada | Situação da evidência |
|---|---|---|---|
| Diagnóstico SPI | `diagnosticos_spi_rf/01_spi/src/main.cpp:13–20,39–44` | Seleção do rádio, transação em modo 0 a 100 kHz e comparação de mil escritas/leituras | Fonte + captura N4 com dez casos visíveis e resumo 1000/0 |
| Diagnóstico RF | `diagnosticos_spi_rf/02_rf/src/main.cpp:75–83` | Coleta de código, número de bits, protocolo e duração pela rc-switch | Fonte + registro R1 de A/B; captura RX integral não recuperada |
| Perfil nativo | `gateway_funcional/main/rf_profile.h:4–6`; gerador `diagnosticos_spi_rf/tools/profile_from_log.py` | Tempo-base, códigos iniciais e 47 registradores migrados para ESP-IDF | Fonte recuperado; frequência calculada pressupõe cristal de 26 MHz |
| Inicialização do CC1101 | `gateway_funcional/main/rf_adapter.cpp:64–68,76–84` | SPI2 a 1 MHz, escrita do perfil, calibração, RX e verificação MARCSTATE | Fonte + registros N1/N2 de identidade e estado |
| Captura de bordas | `gateway_funcional/main/rf_adapter.cpp:86–96` | Instante, duração, sequência e inserção em fila pela ISR | Fonte; `lost_edges` é falha de fila, não perda aérea |
| Decodificação | `gateway_funcional/main/ev1527.hpp:9–22` | Sincronismo e reconstrução dos 24 bits por duração dos pulsos | Fonte do parser restrito ao perfil ensaiado |
| Filtro de pressão | `gateway_funcional/main/ev1527.hpp:34–40` | Dois quadros iguais e rearme após 300 ms | Fonte; distinto da semântica Matter On/Off |
| Cadastro e exclusão | `gateway_funcional/main/rf_adapter.cpp:124–136,157–164` | Defaults, NVS, janela de aprendizagem, validação, commit e clear com zeros | Fonte + recadastro parcial em N1; persistência completa ainda pendente |
| Configurador USB | `configurador_usb/protocolo.py:94–99` | Confirmação de cadastro mediante `LEARN_SAVED` e consulta posterior | Fonte + sessão parcial N2 |
| Início Matter | `gateway_funcional/main/app_main.cpp:200–203` | Início da pilha antes do adaptador RF | Fonte recuperado |
| Alvo OnOff | `alvo_led/main/app_main.cpp:12–19` | Callback do atributo OnOff e escrita em GPIO21 | Fonte + quatro ACTUATE do commissioner em N3; sem medida elétrica/óptica |
| Despacho Matter | `gateway_funcional/main/rf_adapter.cpp:100–107` | Construção de CommandPathParams, escolha On/Off e envio ao cliente | Fonte + respostas históricas L4/N1; retorno local não comprova LED |

O driver `gateway_funcional/main/app_driver.cpp:239–274` e o binding do SDK completam o envio, mas não são apresentados como código autoral. Os trechos escolhidos são contíguos e literais; os arquivos originais recuperados não foram alterados. A instrumentação posterior V4 não integra esta descrição da revisão funcional.
