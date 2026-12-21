# Validação da entrega — 18/11/2026

Executado no ambiente de desenvolvimento:

- 15 testes automatizados passaram: parsing de status com ANSI/prompt;
  rejeição de registro corrompido; `Done` insuficiente; aprendizado e leitura
  posterior; divergência de leitura; slot errado; rejeição e timeout; exclusão
  com leitura de zeros; ausência de confirmação; aceitação local sem atribuir
  atuação física; ação diferente; limpeza do estado ao desconectar; recusa de
  comandos simultâneos; porta inválida; comunicação e desconexão serial real
  usando pseudo-terminal POSIX com pyserial 3.5.
- Verificação de sintaxe dos três módulos Python e testes.
- Importação de Tkinter disponível (Tk 9.0).

Não executado neste ambiente:

- Abertura e inspeção visual da janela: ambiente sem servidor gráfico.
- Execução do configurador no openSUSE do usuário.
- Comunicação com ESP32/CC1101 físico, cadastro e atuação pelo configurador.

Os testes de pseudo-terminal não simulam o rádio nem a pilha Matter. Os testes
físicos anteriores informados pelo usuário validam o firmware e o caminho RF →
Matter; não substituem o teste desta nova interface com o hardware.

Critério de aceite na bancada: abrir app, ler A/B, recadastrar os dois, conferir
LED por RF e pelos botões de teste, salvar log, reiniciar/reconectar e conferir
cadastro persistente. Depois testar exclusão com reinicialização e recadastrar.
