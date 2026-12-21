# Pendências documentais após a coleta

## Recuperado e agora rastreável

- Fontes do gateway, alvo e exemplo de base; correção de CommandPathParams; perfil gerado; configurações/partições finais; manifestos/locks.
- Hash completo dos três ELF, igual ao declarado nos respectivos binários e compatível com prefixos e Compile time dos logs.
- Preparador do alvo com preservação de manifesto. Preparador Matter ainda anterior às mudanças materializadas no projeto.
- Captura visual SPI com attempts=1000/failures=0; SPI local a 100 kHz.
- Quatro ACTUATE no alvo em comandos do commissioner; recadastro A/B em N1; sessão do configurador em 18/11 com confirmação de B e On/Off.
- Diff de typing-extensions, export.sh, args.gn e ferramentas host existentes.
- Pacote de métricas completo, separado da V2, e incompatibilidade do instalador ainda presente.

## Não localizado ou não confirmado

| Pendência | Busca/evidência disponível | Limite concreto |
|---|---|---|
| Todas as conversas desde 30/10 | Sem conversations.json/chat.html nas raízes examinadas | Não há IDs, autores, ramos e timestamps completos; não se inventou exportação |
| Fonte exato congelado na compilação | Fontes atuais, compile_commands de main, DWARF 4, ELF/bin e logs | Sem manifesto histórico de hashes de todos os fontes; igualdade completa fonte/binário não certificada |
| Firmware atualmente gravado | Apenas artefatos e logs históricos | Dispositivos/flash não foram acessados |
| Primeiro teste isolado da placa | Boot posterior disponível | Sketch/log específico do primeiro teste não localizado |
| SPI antes da correção da pinagem | Fonte e captura final disponíveis | Falha inicial bruta não localizada |
| Data civil completa da captura SPI | Tela mostra 3 de nov 15:39; mtime no inventário | Ano/fuso da imagem não confirmados como data do ensaio |
| Captura RX original completa | teste1-bancada.log de zero bytes; R1 com três linhas; perfil final | Sem distribuição temporal de RX ou sequência original de geração |
| Fotografia da montagem real | Captura de tela SPI encontrada | Não confirma orientação física, placa, antena, resistor, ligações ou montagem |
| Persistência completa após clear/reset | clear, novo boot e LEARN_SAVED A/B em N1 | Faltam status de zeros antes/depois do reset e código aprendido diferente do default |
| Validação completa do configurador | N2 datado e coerente com logger; B salvo e status/ações | A truncado nessa sessão; sem captura visual, exclusão pela GUI ou todos os estados de confirmação |
| Fish: comando de ativação funcional | export.sh modificado e export.fish existente | Script misto não valida execução; wrapper/comando efetivamente usado não localizado |
| Recuperação histórica de nlassert/nlio | Headers presentes; status de índice/árvore divergente registrado | Comando, data e sequência da recuperação não confirmados |
| Log final integral host | Binários chip-tool/chip-cert, args.gn e entradas Ninja | Sem transcrição final integral do console nem execução nova |
| Link CHIP/fullclean | Build posterior, size e artefato recuperados | Erro bruto de link e registro do comando fullclean não localizados |
| Correção/aplicação das métricas | Instalador ainda rejeita SRC_DIRS_LIST; hooks ausentes na V2 atual | Nenhum backup de métricas, build, METRIC_ROW ou validação física dessa revisão encontrado |
| 150 tentativas por distância | Contagens do autor na cronologia; trials.csv só com cabeçalho | Sem registros individuais contemporâneos, datas e correspondência por tentativa |
| Originais L1–L4 por nome/hash | Índices recebidos e 46 requests de L4 correlatos em N1 | Arquivos avulsos originais não localizados; não se declarou igualdade de logs |
| Monografia atual | Análise anterior preservada | monografia(1).pdf não localizado nas raízes examinadas; PDFs acadêmicos de outros nomes não foram tratados como a versão atual |
| Validação TX/Matter→RF | Comandos txa/txb somente no diagnóstico | Sem recepção externa registrada ou fluxo integrado |

A busca limitou-se ao pacote atual, Downloads relacionados ao TCC, projetos em esp/esp-matter/examples, esp-idf e metadados relevantes de connectedhomeip. `Escopo_Busca.json` registra o filtro de nomes e exclusões. Não foi feita varredura de toda a pasta pessoal, históricos de terminal, arquivos pessoais não relacionados ou o conteúdo do commissioner. Uma ausência aqui significa “não localizado nesse escopo”, não “nunca existiu”.

## Redações e omissões deliberadas

Os campos retirados são listados em `Revisao_Redacoes.json`, mantendo linhas e hashes dos originais. `Ausencias_Arquivos_Opcionais.json` registra sdkconfig.old, Kconfig.projbuild e size.json por projeto; itens ausentes não foram gerados. SDK completo, managed_components, ambientes Python, objetos/ELF/bin, imagens de partições e os ZIPs brutos não foram incluídos. Artefatos grandes relevantes têm hashes/tamanhos registrados. O armazenamento do commissioner e segredos operacionais permaneceram fora da coleta.

Nenhuma das pendências foi preenchida por novo ensaio, reconstrução de firmware, alteração dos projetos ou suposição de resultado. As partes independentes da coleta foram concluídas.
