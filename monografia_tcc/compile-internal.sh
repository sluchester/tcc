#!/bin/bash
# Script de compilação interna para LaTeX Workshop
# Executa todos os passos sem disparar auto-compilação

DOC="$1"
BASENAME=$(basename "$DOC" .tex)
DIR=$(dirname "$DOC")

# Mudar para o diretório do documento
cd "$DIR"

# Passo 1: Primeira compilação LuaLaTeX
echo "Compilando com LuaLaTeX (1/3)..."
lualatex -shell-escape -synctex=1 -interaction=nonstopmode -file-line-error -recorder "$BASENAME.tex" > /dev/null 2>&1

# Passo 2: Corrigir duplicatas
echo "Corrigindo duplicatas em \bibdata..."
./fix-bibtex.sh > /dev/null 2>&1

# Passo 3: Executar BibTeX
echo "Executando BibTeX..."
bibtex "$BASENAME.aux" > /dev/null 2>&1

# Passo 4: Segunda compilação LuaLaTeX
echo "Compilando com LuaLaTeX (2/3)..."
lualatex -shell-escape -synctex=1 -interaction=nonstopmode -file-line-error -recorder "$BASENAME.tex" > /dev/null 2>&1

# Passo 5: Compilação final LuaLaTeX
echo "Compilando com LuaLaTeX (3/3)..."
lualatex -shell-escape -synctex=1 -interaction=nonstopmode -file-line-error -recorder "$BASENAME.tex" > /dev/null 2>&1

echo "Compilação completa!"
exit 0

