#!/bin/bash
# Complete compilation workflow for the thesis
# Handles the abnTeX2 duplicate \bibdata issue automatically
# Optimized for faster recompilation by checking file changes

# Função para verificar se arquivo precisa ser atualizado
needs_update() {
    local source="$1"
    local target="$2"
    
    if [ ! -f "$target" ]; then
        return 0  # Precisa compilar se o arquivo alvo não existe
    fi
    
    if [ "$source" -nt "$target" ]; then
        return 0  # Precisa compilar se o arquivo fonte é mais novo
    fi
    
    return 1  # Não precisa compilar
}

# Função para encontrar arquivos .tex mais recentes que o PDF
tex_files_newer_than_pdf() {
    if [ ! -f "monografia.pdf" ]; then
        return 0
    fi
    
    find . -name "*.tex" -newer "monografia.pdf" 2>/dev/null | grep -q .
    return $?
}

# Função para verificar se arquivos de bibliografia mudaram
bib_files_changed() {
    if [ ! -f "monografia.bbl" ]; then
        return 0  # Precisa executar BibTeX se .bbl não existe
    fi
    
    # Verifica se referencias.bib ou arquivos .tex mudaram desde a última execução do BibTeX
    if [ -f "referencias.bib" ] && [ "referencias.bib" -nt "monografia.bbl" ]; then
        return 0
    fi
    
    # Verifica se algum .tex mudou (pode ter novas citações)
    if tex_files_newer_than_pdf; then
        return 0
    fi
    
    return 1
}

# Verifica arquivo de controle para compilação única
CONTROL_FILE=".compile-once"
if [ -f "$CONTROL_FILE" ]; then
    echo "Arquivo de controle encontrado. Compilando apenas uma vez..."
    echo 1 > compile.log
    echo "Compilação única LaTeX..."
    lualatex -shell-escape -synctex=1 -interaction=nonstopmode -file-line-error -recorder "monografia.tex"
    ./fix-bibtex.sh
    rm -f abntex2-options.bib
    echo ""
    echo "Compilação única concluída! PDF gerado: monografia.pdf"
    exit 0
fi

# Verifica se precisa de compilação completa
FORCE_FULL="${1:-}"
FIRST_TIME=0

if [ "$FORCE_FULL" = "--full" ] || [ "$FORCE_FULL" = "-f" ]; then
    echo "Forçando compilação completa..."
    NEEDS_BIBTEX=1
    NEEDS_COMPILE=1
    FIRST_TIME=1
elif [ ! -f "monografia.pdf" ]; then
    echo "PDF não encontrado. Compilação completa na primeira vez..."
    NEEDS_BIBTEX=1
    NEEDS_COMPILE=1
    FIRST_TIME=1
elif tex_files_newer_than_pdf; then
    echo "Arquivos .tex modificados detectados..."
    NEEDS_COMPILE=1
    
    if bib_files_changed; then
        echo "Mudanças em bibliografia detectadas..."
        NEEDS_BIBTEX=1
    else
        NEEDS_BIBTEX=0
    fi
else
    echo "Nenhuma mudança detectada. PDF está atualizado!"
    echo "Use './compile.sh --full' para forçar recompilação completa."
    exit 0
fi

# Passo 1: Primeira compilação LaTeX
if [ "$NEEDS_COMPILE" = "1" ]; then
    echo 1 > compile.log
    echo "Passo 1: Primeira compilação LaTeX..."
    lualatex -shell-escape -synctex=1 -interaction=nonstopmode -file-line-error -recorder "monografia.tex"
    ./fix-bibtex.sh
    rm -f abntex2-options.bib
fi

# Passo 2: Executar BibTeX (se necessário)
if [ "$NEEDS_BIBTEX" = "1" ]; then
    echo 2 >> compile.log
    echo ""
    echo "Passo 2: Executando BibTeX..."
    bibtex monografia.aux
    
    # Após BibTeX, sempre precisa recompilar
    NEEDS_COMPILE=1
fi

# Passo 3: Segunda compilação LaTeX (só na primeira vez ou após BibTeX)
# Só executa se for primeira vez ou se BibTeX foi executado
if [ "$FIRST_TIME" = "1" ] || [ "$NEEDS_BIBTEX" = "1" ]; then
    echo 3 >> compile.log
    echo ""
    echo "Passo 3: Segunda compilação LaTeX..."
    lualatex -shell-escape -synctex=1 -interaction=nonstopmode -file-line-error -recorder "monografia.tex"
    ./fix-bibtex.sh
    rm -f abntex2-options.bib
fi

# Passo 4: Compilação final (só na primeira vez ou após BibTeX)
# Só executa se for primeira vez ou se BibTeX foi executado
if [ "$FIRST_TIME" = "1" ] || [ "$NEEDS_BIBTEX" = "1" ]; then
    echo 4 >> compile.log
    echo ""
    echo "Passo 4: Compilação final LaTeX..."
    lualatex -shell-escape -synctex=1 -interaction=nonstopmode -file-line-error -recorder "monografia.tex"
    ./fix-bibtex.sh
    rm -f abntex2-options.bib
fi

echo 6 >> compile.log
echo ""
echo "Compilação completa! PDF gerado: monografia.pdf"

