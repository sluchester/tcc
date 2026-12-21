# Verificação da entrega — 28/10/2026

## Executado neste ambiente

- Compilação do teste C++ portátil com `-std=c++17 -Wall -Wextra -Werror`: aprovada.
- Execução do decoder com quadros sintéticos: aprovada para reconstrução de 24 bits, variação temporal de ±10%, rejeição de mensagens curtas/longas/inválidas, recuperação por sincronismo, supressão de repetição e nova pressão após silêncio.
- Sete testes Python dos utilitários: aprovados. Cobrem perfil válido, rejeição de Manchester, códigos A/B iguais e outro protocolo, preservação de administrador ACL, recusa de ACL sem administrador e denominador/latência ausente na análise de ensaios.
- Verificação sintática dos scripts Python (`py_compile`): aprovada.
- Conferência das APIs principais contra o commit ESP-Matter indicado em VERSIONS.json: realizada. Isso não equivale à compilação/linkagem completa do SDK.

## Não executado

- Testes elétricos, leitura SPI ou recepção/transmissão em um CC1101 físico.
- Medição do controle comprado, frequência, códigos A/B ou pulso T.
- Compilação/linkagem do overlay ESP-Matter e do alvo LED com o SDK completo.
- Commissioning, binding, ACL em dispositivos reais, confirmação de atuação e latência física.
- Aplicativo móvel: há plano e contrato proposto, não implementação completa.

O arquivo `03_matter_overlay/rf_profile.h` bloqueia a compilação intencionalmente até receber um perfil capturado na bancada. Não substituir por valores de teste para alegar compatibilidade com o controle.

As fixtures dos testes são sintéticas e estão separadas dos dados experimentais. `docs/trials.csv` contém somente o cabeçalho.

## Compilação Arduino

A compilação completa dos exemplos Arduino não foi confirmada. Uma tentativa encontrou conflitos de nomes com constantes do core Arduino, corrigidos nos dois exemplos. A tentativa seguinte avançou pela compilação, mas foi interrompida antes da conclusão; a retomada exigiu reinstalação das dependências. Portanto, os exemplos são código inicial com compilação/linkagem pendentes, e não firmwares comprovadamente prontos para gravação.
