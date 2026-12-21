# Origem das referências SDK

Arquivos sob esp-matter/ são do repositório Espressif esp-matter, HEAD b43e5a8808f6c3cafa33fd5bfa1576bf74dc2fb7; não são apresentados como autoria própria do TCC. O driver HEAD foi obtido por git show, e os demais arquivos foram copiados seletivamente do checkout local. Caminhos originais e hashes estão no inventário.

Arquivos sob esp-idf/ são do ESP-IDF, HEAD 7101770dc6db2667b3c477cc31365dd1acd6db4e (v6.0.2), com mudança local em export.sh documentada no diff. Export.fish não foi executado.

Arquivos sob connectedhomeip/ têm a base 99a81bd32986c5292b0b1c9245c8e247c2ad717d, com constraints local alterado. Os headers de nlassert/nlio pertencem às bibliotecas upstream em seus submódulos; HEADs, índice e diretórios include locais estão documentados nas consultas Git. Não são implementação autoral RF.

Arquivos sob platformio/ são metadados das bibliotecas instaladas rc-switch e SmartRC-CC1101, não fontes autorais. Os arquivos de manifesto/lock dos projetos identificam os componentes Espressif e suas versões resolvidas. Nenhum SDK ou managed_components inteiro foi copiado.

As consultas Git registram comandos/saídas e timestamps dos commits. Tais datas não provam execução em bancada. Os binários e objetos apenas tiveram metadados/hashes lidos, e não estão na entrega.
