#!/bin/bash
# Fix duplicate \bibdata commands in monografia.aux
# Removes any references to abntex2-options which causes text to appear in PDF

if [ -f "monografia.aux" ]; then
    # Remove line with abntex2-options
    sed -i '/abntex2-options/d' monografia.aux
    echo "Fixed duplicate \\bibdata commands in monografia.aux"
else
    echo "monografia.aux not found"
    exit 1
fi

# Also remove the abntex2-options.bib file if it exists
if [ -f "abntex2-options.bib" ]; then
    rm "abntex2-options.bib"
fi
