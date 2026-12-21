# Configurador USB — Gateway Matter 433 MHz

Esta cópia inclui o painel **Ensaios de desempenho…**. Para instalar o firmware
instrumentado e coletar métricas, siga primeiro o `LEIA-ME.md` na pasta pai
`metricas_gateway`. As instruções abaixo descrevem as funções de cadastro da
interface original, que continuam disponíveis fora dos ensaios.

Primeira interface gráfica para o firmware `rf_matter_switch` já validado na bancada.
Revisão: 18/11/2026. Requer Python 3.10+, Tkinter e pyserial 3.5.

## O que esta versão faz

- Seleciona a porta USB do gateway (ESP32 conectado ao CC1101).
- Consulta os códigos A/B e os contadores do firmware.
- Abre a janela de aprendizado de A ou B por 30 segundos.
- Aguarda `LEARN_SAVED` e consulta os códigos novamente antes de informar cadastro salvo.
- Envia On/Off para testar o caminho Matter sem pressionar o controle.
- Apaga os dois códigos com confirmação na interface e verifica se ambos retornam zero.
- Exibe os logs e permite salvar as últimas 10.000 linhas da sessão em arquivo de texto.

Não precisa modificar, compilar ou gravar o firmware. O cadastro continua na NVS
do ESP32; o computador não precisa ficar conectado para o controle funcionar.
O app não altera comissionamento, rede Wi-Fi, binding, ACL ou partições.
A→On e B→Off continuam fixos nesta versão. A integração de um aplicativo móvel
e a seleção gráfica de destinos Matter são etapas posteriores.

## Instalação no openSUSE, usando Fish

Extraia o ZIP em `~/Downloads`. A pasta extraída deve ser `configurador_usb`.
Feche `idf.py monitor` com **Ctrl+]** e qualquer outro monitor que use a porta.
Use um terminal comum; não é necessário carregar os ambientes ESP-IDF/Matter.

```fish
cd ~/Downloads/configurador_usb
python3 -c 'import tkinter; print("Tk disponível:", tkinter.TkVersion)'
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python configurador.py --port /dev/ttyACM0 --baud 115200
```

Nas próximas execuções, somente:

```fish
cd ~/Downloads/configurador_usb
.venv/bin/python configurador.py --port /dev/ttyACM0 --baud 115200
```

O uso direto de `.venv/bin/python` dispensa ativação do ambiente no Fish.
Se o import de Tkinter falhar, instale o pacote Tkinter correspondente à versão
do Python da distribuição antes de continuar. `pip install tkinter` não substitui
esse pacote do sistema. Caso a porta seja diferente, use Buscar portas ou digite
o caminho correto. O baud rate deve coincidir com o console do firmware.

## Primeiro uso

1. Deixe os dois ESP32 ligados e conectados à mesma rede usada nos testes.
2. Conecte a USB **do gateway**, selecione a porta e clique em **Conectar**.
3. Aguarde a consulta inicial. Devem aparecer os códigos salvos no gateway.
4. Clique em **Cadastrar A**. Aguarde “Pressione A…” e pressione A por cerca de
   meio segundo. Aguarde “Botão A salvo” e o código `14363809`.
5. Repita **Cadastrar B**, usando B; código esperado deste controle: `14363810`.
6. Pressione A/B e observe o LED no segundo ESP32.
7. Use **Testar Ligar** / **Testar Desligar** para enviar as ações sem RF.
8. Salve o log, desconecte pelo app e reinicie o gateway pelo EN. Reconecte,
   consulte os códigos e confirme a persistência e o funcionamento de A/B.

Para testar exclusão, clique em **Apagar cadastro A/B**, confirme, aguarde ambos
aparecerem como “Desabilitado” e teste os botões. Reinicie e consulte novamente.
Depois recadastre A e B para restaurar o uso normal.

O firmware atual salva o primeiro código válido na janela de aprendizado:
pressione somente o botão escolhido enquanto a janela estiver aberta. Não existe
uma segunda tela de confirmação do código antes da gravação nesta versão.
Desconectar o app não cancela uma janela já aberta no ESP32; ela expira em 30 s.

## Como interpretar os resultados

`Done` é a resposta do console ao recebimento do comando e não comprova gravação.
O app espera registros do adaptador e faz leitura posterior do cadastro.
Ausência de confirmação gera timeout, sem presumir sucesso. Uma linha misturada
ou corrompida não é reconstruída: consulte o status novamente.

No teste On/Off, `ESP_OK` comprova aceitação pela rotina local. A mensagem
`Send command success` é exibida como uma resposta Matter observada. Como o
firmware não fornece um identificador comum para correlacionar cada clique com
o callback, ela não é atribuída exclusivamente ao clique: também pode vir de
uma pressão RF. O LED deve ser observado para confirmar a atuação física.

O contador “Ações RF” corresponde a `dispatches` do firmware e não inclui
necessariamente os testes On/Off enviados pelo console. `lost_edges` mede
perdas de inserção na fila, não toda possível perda de recepção RF.

O log exportado contém horários de recebimento no computador, que não medem
latência ponta a ponta. A retenção é de 10.000 linhas, e nada é salvo
automaticamente ao fechar o aplicativo.

## Diagnóstico

| Sintoma | Ação |
|---|---|
| Porta ocupada | Feche `idf.py monitor`, PlatformIO e outros monitores; reconecte. |
| Permissão negada | Use a mesma conta/permissões com que o monitor já funcionava; não execute o app como root. |
| USB conecta, mas não aparece cadastro | Confira se selecionou o ESP32 do gateway, baud rate e console ativo. Aguarde o boot e clique em Consultar status. |
| Caracteres ilegíveis | Confira baud rate e cabo/porta. |
| Sem confirmação no prazo | Consulte status; o comando pode ter sido executado sem que o log de confirmação fosse recebido. |
| Janela de aprendizado expirou | Clique em Cadastrar novamente e pressione o botão correto. |
| Código recusado | O firmware não aceita zero nem A e B com o mesmo código. |
| USB desconectada durante cadastro | A janela continua no ESP32 até expirar; reconecte e consulte o estado real. |
| ESP32 reinicia ao abrir USB | Alguns adaptadores podem causar pulso nas linhas de controle ao abrir a porta. Aguarde o boot e consulte novamente. |

## Desenvolvimento e verificação

- `configurador.py`: interface Tkinter e coordenação das operações.
- `transporte.py`: conexão serial em thread, sem bloquear a interface.
- `protocolo.py`: interpretação dos logs e estado das operações.
- `tests/`: testes de protocolo e integração serial com pseudo-terminal POSIX.

```fish
.venv/bin/python -m unittest discover -s tests -v
```

Consulte `VALIDACAO.md` para distinguir os testes executados das verificações
que ainda precisam acontecer na bancada.

Referência de implementação serial:
https://pyserial.readthedocs.io/en/latest/pyserial_api.html
