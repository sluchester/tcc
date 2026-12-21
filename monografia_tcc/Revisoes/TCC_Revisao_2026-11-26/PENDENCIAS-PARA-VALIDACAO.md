# O que ainda precisa de validação ou escrita do autor

1. **150 ensaios por distância:** fornecer registros individuais das 50 tentativas em 1, 3 e 5 m, com data, botão, distância, resultado, condições de bancada e, se possível, correlação com gateway, Matter e LED. A tabela atual conserva as contagens como informação agregada do autor.
2. **Montagem física:** fotografar e identificar placa, módulo CC1101, orientação dos pinos, antena, alimentação, fios e circuito do LED no GPIO21; confirmar se o resistor de 330 Ω foi efetivamente usado e identificar o modelo do módulo/controle. Não inferir esses detalhes só pelo fonte.
3. **Persistência:** registrar com firmware identificado a sequência aprender código diferente do default → consultar → reiniciar → consultar; depois excluir → consultar zeros → reiniciar → confirmar zeros → recadastrar. N1 documenta partes, mas não fecha essa sequência.
4. **Configurador USB:** registrar telas ou vídeo e log de cada operação da GUI, especialmente aprendizagem de A, exclusão, confirmações e tratamento de falha. N2 já confirma parcialmente B, consulta e On/Off.
5. **Caracterização RF:** guardar captura RX completa com amostras dos tempos, identificar o controle comercial e medir a portadora caso deseje afirmar frequência real. O valor calculado/configurado não é uma medição independente.
6. **Métricas, se forem incluídas:** corrigir e integrar a revisão V4 em uma versão identificada, compilar e testar na placa, registrar latências e definir exatamente os eventos de início/fim. A monografia atual não apresenta esses resultados.
7. **Fechamento acadêmico:** conferir nome/modelo físico dos componentes, fotografias e legendas, ficha catalográfica/folha de aprovação quando emitidas, orientação da instituição e referências antes da submissão.

Os itens 1–4 afetam diretamente a força das conclusões já descritas. A ausência desses dados está explicitada nos capítulos, sem valores inventados.
