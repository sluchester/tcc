# Por que não usar `compile.sh` na extensão LaTeX Workshop?

## O Problema do Loop Infinito

Quando você usa `compile.sh` como uma ferramenta no LaTeX Workshop, a extensão entra em **loop infinito de compilação**.

### Por que isso acontece?

1. **Auto-compilação ativada**: A configuração tem `"latex-workshop.latex.autoBuild.onSave.enabled": true`
2. **Detecção de mudanças**: Quando `compile.sh` executa internamente:
   - Gera `monografia.aux` 
   - Gera `monografia.bbl`
   - Gera outros arquivos auxiliares
3. **LaTeX Workshop detecta**: A extensão vê que arquivos foram modificados
4. **Reinicia a compilação**: Como a auto-compilação está ativa, ela tenta compilar novamente
5. **Loop**: O processo se repete infinitamente

### Por que funciona no terminal?

No terminal, você está executando o script uma única vez manualmente. Não há nenhum processo de observação de arquivos que detecte mudanças e reinicie a compilação.

## A Solução Correta

Use a receita **"IFSC Thesis (Full Compilation)"** que está configurada em `.vscode/settings.json`:

```json
{
  "name": "IFSC Thesis (Full Compilation)",
  "tools": [
    "lualatex",
    "fix-bibtex",
    "bibtex",
    "lualatex",
    "lualatex"
  ]
}
```

Esta receita executa cada comando **separadamente**, permitindo que o LaTeX Workshop controle melhor o processo e evita o loop.

## Quando usar cada método?

### No VS Code (LaTeX Workshop):
✅ **Use**: A receita "IFSC Thesis (Full Compilation)"  
❌ **Não use**: `compile.sh` diretamente na extensão

### No Terminal:
✅ **Use**: `./compile.sh` quando quiser compilar rapidamente  
✅ **Use**: Os comandos individuais para mais controle

## Como usar a receita correta

1. Pressione `Ctrl+Shift+P` (ou `Cmd+Shift+P` no Mac)
2. Digite: `LaTeX Workshop: Build with recipe`
3. Selecione: **"IFSC Thesis (Full Compilation)"**

Isso executará todos os passos necessários sem entrar em loop!

