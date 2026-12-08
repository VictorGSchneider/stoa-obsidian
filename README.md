# Stoa para Obsidian

Tema com a identidade do StoaLinux: obsidiana, mármore e pergaminho envelhecido. Só escuro.

## Instalação

Copie `manifest.json` e `theme.css` para `<vault>/.obsidian/themes/Stoa/` e escolha **Stoa** em
Configurações → Aparência → Temas.

## Fontes

EB Garamond em tudo (texto, interface e código), instalada no sistema.
As fontes definidas em Configurações → Aparência têm prioridade sobre as do tema.

## O templo

Colunas jônicas ladeando a nota, página em rolo de pergaminho, frisos de meandro, coroa de louros,
pórtico na aba vazia e mosaico atrás do grafo. As colunas somem em painéis com menos de 700px.

Edite `src/base.css` (paleta) ou `src/temple.css` (ornamentos) e rode `python3 build.py`.
O `theme.css` é gerado.

## Licença

GPL-3.0. Veja [LICENSE](LICENSE).
