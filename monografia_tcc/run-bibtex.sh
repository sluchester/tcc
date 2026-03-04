#!/bin/bash
# Wrapper script to run bibtex correctly from LaTeX Workshop

# Get the document name (without extension)
DOC="$1"
BASE="${DOC%.aux}"
BASE="${BASE%.tex}"

# Change to the directory of the document
cd "$(dirname "$BASE")"

# Run bibtex on the base name only
bibtex "$(basename "$BASE")"

