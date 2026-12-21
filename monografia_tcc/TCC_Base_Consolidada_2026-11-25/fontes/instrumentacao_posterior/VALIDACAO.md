# Verificação e limites da entrega

Estado em 19/11/2026. Não contém resultados experimentais do hardware.

Verificado em ambiente de desenvolvimento:

- Núcleo C++ compilado com C++17, `-Wall -Wextra -Werror -pedantic` e executado:
  estados do ensaio, IDs distintos, resultados correlacionados, callback duplicado,
  resposta tardia, prazo absoluto, limite de concorrência e overflow.
- 14 testes Python de leitura/exportação e transformação dos fontes:
  denominadores, latências, dump ausente/incompleto/corrompido, IDs repetidos,
  resultados pendentes, ensaio sem recepções, overflow, p95 e campos vazios.
- Instalador comparado com a base do ZIP original e com a correção já feita de
  `CommandPathParams`; transformação do driver oficial e idempotência verificadas.
- Verificação de sintaxe Python.
- 15 testes do configurador anterior e transporte serial com pseudo-terminal
  passaram novamente na pasta atualizada.
- Fluxo completo de instalação e restauração exercitado em projeto temporário,
  conferindo preservação de perfil RF, sdkconfig e partições.

As assinaturas de binding, `request_data`, callbacks de invoke e `StatusIB`
foram conferidas no código-fonte das revisões fixadas. O código não modifica o SDK.

Ainda exige verificação no ambiente do usuário:

- Build/link completo com ESP-IDF/esp-matter: SDK e toolchain ESP32 não estão
  instalados neste ambiente de desenvolvimento.
- Abertura/inspeção visual do painel Tkinter: ambiente sem servidor gráfico.
- Comunicação com ESP32 físico, correlação dos callbacks reais e ensaio com LED.
- Memória livre e efeito da instrumentação no firmware de bancada.

O núcleo usa 256 registros fixos na RAM e limita pendências a oito. Uma avaliação
de latência desta versão deve identificar que a instrumentação/logs estão ativos.
Testes sintéticos não substituem a validação física; não foram apresentados como
amostras de desempenho do gateway.

Fontes primárias usadas para a integração:

- https://github.com/espressif/esp-matter/blob/b43e5a8808f6c3cafa33fd5bfa1576bf74dc2fb7/components/esp_matter/esp_matter_client.h
- https://github.com/espressif/esp-matter/blob/b43e5a8808f6c3cafa33fd5bfa1576bf74dc2fb7/components/esp_matter/esp_matter_client.cpp
- https://github.com/espressif/esp-matter/blob/b43e5a8808f6c3cafa33fd5bfa1576bf74dc2fb7/examples/light_switch/main/app_driver.cpp
- https://github.com/espressif/connectedhomeip/blob/99a81bd32986c5292b0b1c9245c8e247c2ad717d/src/app/clusters/bindings/binding-table.h
- https://github.com/espressif/connectedhomeip/blob/99a81bd32986c5292b0b1c9245c8e247c2ad717d/src/app/MessageDef/StatusIB.h
