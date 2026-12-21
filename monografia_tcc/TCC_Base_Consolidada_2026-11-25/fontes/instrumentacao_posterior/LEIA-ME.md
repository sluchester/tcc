# Métricas do gateway RF → Matter — versão 1

Entrega de 19/11/2026 para o protótipo ESP32-WROOM-32 + CC1101 e alvo Matter com LED.
Implementação preparada para esp-matter `b43e5a8808f6c3cafa33fd5bfa1576bf74dc2fb7`,
connectedhomeip `99a81bd32986c5292b0b1c9245c8e247c2ad717d` e ESP-IDF v6.0.2.

## O que foi acrescentado

- Modo de ensaio com início, encerramento e número de pressões informado pelo operador.
- ID por solicitação, propagado pelo binding e capturado nos callbacks Matter.
- Registros de reconhecimento RF, tentativa de solicitação, entrada no envio e conclusão.
- Resultados: sucesso, erro de envio, erro de resposta, timeout, erro de binding e limite de concorrência.
- Exportação de CSV, resumo JSON e dump original pelo painel de ensaios do configurador USB.
- Resumo com contagens, razões de sucesso, mediana, p95 pelo método nearest-rank e máximo.
- Rejeição de dumps incompletos, linhas ausentes, IDs repetidos e ensaios com overflow.

O firmware deve ser recompilado uma vez para receber esta instrumentação.
Depois disso, iniciar e exportar ensaios não exige nova compilação.
Não é um firmware binário pré-compilado: o build completo deve ser feito no ambiente do usuário.

## 1. Instalar na cópia que já funciona

Extraia o ZIP em `~/Downloads`, criando `~/Downloads/metricas_gateway`.
Feche o configurador/monitor que estiver usando a USB. Os comandos abaixo são para Fish.

Primeiro, confira as alterações sem escrever:

```fish
cd ~/Downloads/metricas_gateway
python3 tools/instalar_metricas.py /home/luan.barros/esp/esp-matter/examples/rf_matter_switch
```

Se a verificação terminar, aplique:

```fish
python3 tools/instalar_metricas.py /home/luan.barros/esp/esp-matter/examples/rf_matter_switch --apply
```

O instalador valida o commit e os pontos de integração. Altera `main/rf_adapter.cpp`,
acrescenta um hook em `main/app_driver.cpp` e adiciona três arquivos `rf_metrics*`.
Não altera arquivos do SDK nem o projeto original `light_switch`. Preserva
`rf_profile.h`, `sdkconfig`, `partitions.csv` e os dados na placa. O backup dos fontes
anteriores e das configurações fica em `rf_matter_switch/backup_metricas_DATA_HORA`.
Se os fontes locais forem diferentes dos marcadores esperados, o instalador para
antes de escrever; envie a mensagem para adaptar a alteração à sua cópia.

## 2. Compilar e gravar

No terminal de desenvolvimento, carregue o ambiente que já funcionou:

```fish
source /home/luan.barros/esp-idf/export.fish
set -gx ESP_MATTER_PATH /home/luan.barros/esp/esp-matter
set -gx _PW_ACTUAL_ENVIRONMENT_ROOT "$ESP_MATTER_PATH/connectedhomeip/connectedhomeip/.environment"
set -gx ZAP_INSTALL_PATH "$_PW_ACTUAL_ENVIRONMENT_ROOT/cipd/packages/zap"
fish_add_path --path --append "$_PW_ACTUAL_ENVIRONMENT_ROOT/cipd/packages/pigweed" "$ESP_MATTER_PATH/connectedhomeip/connectedhomeip/out/host"
cd "$ESP_MATTER_PATH/examples/rf_matter_switch"
idf.py reconfigure
idf.py build
```

Somente se o build concluir:

```fish
idf.py size
idf.py -p /dev/ttyACM0 flash monitor
```

Não executar `set-target` nem `erase-flash`. A proposta mantém o cadastro,
comissionamento, binding e ACL já usados. Confira A/B e o LED após gravar.
`light_switch.elf` continua sendo o nome esperado do executável deste projeto.

## 3. Abrir o configurador atualizado

Saia do monitor com **Ctrl+]**. Em um terminal comum:

```fish
cd ~/Downloads/metricas_gateway/configurador_usb
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python configurador.py --port /dev/ttyACM0 --baud 115200
```

Essa pasta contém a interface USB anterior com o painel adicional. Conecte à USB
do gateway, confira o cadastro e abra **Ensaios de desempenho…** no menu.
Use exatamente um binding unicast OnOff. A configuração anterior para o alvo
`0x5164`, endpoint 1, atende a essa condição. O código recusa múltiplos destinos
e grupos para evitar atribuir várias respostas a uma única tentativa.

## 4. Primeiro ensaio curto — conferir a instrumentação

1. Deixe o alvo ligado, conectado à rede e o controle a aproximadamente 1 m.
2. Configure **10 pressões planejadas** e clique em **Iniciar ensaio**.
3. Aguarde `phase=running`. Não pressione antes dessa confirmação.
4. Faça 5 ciclos A→B, totalizando 10 pressões. Como protocolo inicial, mantenha
   cada pressão por cerca de 1 s, solte e aguarde cerca de 2 s. Conte os eventos.
5. Informe a quantidade realmente realizada (10, se não houve engano) e clique
   em **Encerrar coleta**. Não pressione mais botões após encerrar.
6. Aguarde `phase=finished`. Solicitações pendentes podem levar cerca de 8 s
   para receber classificação final. Um callback já recebido pode finalizar antes.
7. Clique em **Exportar CSV + resumo** e escolha `ensaio_1m_visada.csv`.

Serão gerados três arquivos no local escolhido:

- `ensaio_1m_visada.csv`: um registro por ação RF reconhecida durante o ensaio;
- `ensaio_1m_visada.resumo.json`: contagens e estatísticas;
- `ensaio_1m_visada.dump.txt`: registros recebidos para conferência/reprocessamento.

O início de outro ensaio substitui os registros da RAM. Reiniciar o ESP32 perde
o ensaio ainda não exportado, mas não apaga os códigos RF salvos na NVS.
Depois do teste curto, faça os ensaios de 100 pressões por condição.
Mude somente uma condição de cada vez e use nomes de arquivos diferentes.
Anote distância medida, obstáculo, orientação, bateria e ambiente de rede.

## 5. Definições das métricas

Cada linha tem `session` (aleatório por boot), `trial` (ensaio), `id` (solicitação),
`slot`, `code`, quatro tempos em microssegundos, `result` e `error`.

| Campo | Definição |
|---|---|
| `rf_us` | Relógio do gateway logo após o filtro aceitar uma pressão; não é o instante físico da pressão. |
| `request_us` | Instante anterior à chamada de solicitação via binding, após obter o lock Matter. Inclui estabelecimento de sessão no tempo até a resposta. |
| `invoke_us` | Instante do callback de binding que inicia a chamada de envio. Permite inspecionar espera por sessão/encaminhamento. |
| `done_us` | Instante de entrada no callback de resposta/erro ou de classificação por timeout. |
| `rf_matter_ms` | `(done_us - rf_us)/1000`, somente quando houve sucesso. |
| `matter_ms` | `(done_us - request_us)/1000`, somente quando houve sucesso. |

Tempos inexistentes no CSV bruto são `-1`; as latências de sucesso ficam vazias
nas falhas. A análise não converte ausências em zero. Todos os tempos usam o mesmo
relógio monotônico do gateway. Não se subtraem relógios de ESP32 diferentes.

O ID é transportado em `request_data` como token inteiro e capturado por valor
nos callbacks individuais. Não se usa “a próxima linha Send command success”.
Respostas tardias ou repetidas não concluem outra solicitação. A implementação
é específica do ESP32 clássico e do SDK fixado; não transportar os tokens para
outra arquitetura sem revisar o mecanismo.

### Resultados e denominadores

| Resultado | Significado |
|---|---|
| `success` | Resposta Matter com status de sucesso para aquela solicitação. |
| `send_error` | Falha local ao solicitar/gerar o envio. |
| `response_error` | Resposta de erro ou erro de interação informado pelo cliente. |
| `timeout` | Timeout do cliente ou ausência de resultado dentro do prazo total de 8 s desde o reconhecimento RF. Pode incluir espera por sessão; não identifica perda de pacote. |
| `binding_error` | Não há exatamente um binding unicast compatível. |
| `busy` | Já havia oito solicitações pendentes; essa ação foi registrada, mas não encaminhada. |

`submitted` conta linhas com `request_us >= 0`: solicitações tentadas pela API,
não pacotes transmitidos pelo rádio Wi-Fi. `matter_success_pct` divide sucessos
por solicitações tentadas. Falhas de binding e busy também aparecem no resumo,
mas não entram nesse denominador, porque não chegaram à API de solicitação.

`rf_count_ratio_pct` divide reconhecimentos pela quantidade de pressões informada.
`confirmed_per_physical_count_pct` divide confirmações pela mesma quantidade.
São **razões de contagens**, não uma comprovação individual de sucesso físico:
uma duplicação e uma pressão perdida podem se compensar. Valores acima de 100%
não são ocultados; indicam possível duplicação, interferência ou erro de contagem.
O software não pode contar um sinal que não recebeu nem medir perda absoluta
de quadros transmitidos pelo controle. Por isso, não chamar essas métricas de
“perda de pacotes RF”.

O resumo informa quantas amostras de sucesso entraram na mediana/p95/máximo e
mantém as falhas separadas. `lost_edges` do status RF continua sendo diagnóstico
de fila, não medida de perda de pacotes. Não há contagem de retransmissões MRP
nesta entrega. A atuação física do LED deve ser registrada como observação
separada; o callback de sucesso não mede o instante físico de iluminação.

## 6. Limites do ensaio e interferências

- Máximo de 200 pressões planejadas e 256 registros por ensaio. Overflow invalida a exportação estatística.
- Nenhum CSV é impresso durante a coleta; o dump é emitido somente após encerramento.
- Os logs normais da pilha e da recepção continuam ativos e fazem parte da configuração ensaiada.
- Não executar aprendizado, clear, testes manuais, comissionamento ou alterações de binding durante a coleta.
- O firmware recusa novos comandos RF de configuração enquanto estiver em coleta/drenagem.
- Uma janela de aprendizado já aberta é encerrada ao detectar um ensaio ativo.
- Não operar botão físico do ESP32 ou outro controlador Matter durante o ensaio.
- Não reiniciar placas nem desconectar a alimentação antes de exportar.
- Uma interrupção USB não apaga os registros da RAM se o gateway continuar alimentado; reconecte e consulte.
- O prazo total de 8 s é uma decisão do experimento. Uma resposta posterior não transforma o resultado em sucesso dentro desse prazo.

## 7. Alternativa pelo console

Se preferir coletar sem o painel:

```text
matter esp perf start 100
matter esp perf status
```

Faça as pressões e então informe a quantidade realmente realizada:

```text
matter esp perf stop 100
matter esp perf status
matter esp perf dump
```

`dump` só funciona em `phase=finished`. Salve o log completo. Para processá-lo:

```fish
cd ~/Downloads/metricas_gateway/configurador_usb
.venv/bin/python metricas.py /caminho/ensaio.log /caminho/ensaio.csv
```

## 8. Retornar ao firmware anterior

Use o caminho exato do backup impresso pelo instalador:

```fish
cd ~/Downloads/metricas_gateway
python3 tools/restaurar_metricas.py /home/luan.barros/esp/esp-matter/examples/rf_matter_switch/backup_metricas_DATA_HORA
```

Recompile e grave a aplicação novamente. Não é necessário apagar flash.
Veja `VALIDACAO.md` para os testes executados e as limitações desta entrega.
