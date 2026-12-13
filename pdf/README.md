# Guia da Clínica em PDF

`Zenna-Guia-da-Clinica.pdf` é a versão em livro da Central de Ajuda, pensada para enviar a quem vai abrir uma clínica no Zenna: capa, sumário, listas de figuras e tabelas, capítulos com página de abertura, referências cruzadas com número de página, QR Codes para os vídeos, checklist de abertura, glossário e índice remissivo.

## Gerar de novo (depois de mudar os Markdown de `docs/`)

```bash
pip install weasyprint markdown-it-py mdit-py-plugins beautifulsoup4 segno pikepdf pillow
```

```bash
python3 pdf/build.py
```

O processo leva cerca de um minuto (o livro é renderizado duas vezes para o índice remissivo sair sem páginas repetidas).

## Onde mexer

| Quero mudar… | Arquivo |
|---|---|
| Ordem das páginas, capítulos e textos de abertura | `LIVRO`, no início de `build.py` |
| Termos do índice remissivo | `TERMOS_INDICE`, em `build.py` |
| Apresentação, checklist e glossário | `conteudo/*.md` |
| Cores, fontes e diagramação | `livro.css` |

A trilha do consultório pessoal (`docs/pessoal/`) e a página inicial do site ficam de fora, por não serem o foco de quem abre uma clínica; links para elas aparecem como texto simples.

Fontes: DM Sans e Playfair Display (SIL Open Font License), em `fonts/`.
