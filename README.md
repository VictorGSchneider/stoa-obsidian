# Stoa para Obsidian

![Stoa](./screenshot.png)

A Roman temple for your notes: Ionic columns, a dark parchment scroll, Greek key friezes, laurel and a mosaic behind the graph. Dark only. Uses EB Garamond if installed (falls back to Georgia).

Tema com a identidade do StoaLinux: obsidiana, mármore e pergaminho envelhecido. Só escuro.

## Instalação

Pela loja: Configurações → Aparência → Temas → Gerenciar, e busque **Stoa** (depois da publicação).

Manual: copie `manifest.json` e `theme.css` para `<vault>/.obsidian/themes/Stoa/` e escolha **Stoa** em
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
