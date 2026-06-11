# CALENDÁRIO — SC Mais Inovação (Keynote → Figma)

Conversão do deck `CALENDARIO_SC_Mais_Inovacao.key` (Keynote, 5 slides) para
um formato editável no Figma.

## Conteúdo

| Pasta | Descrição |
|-------|-----------|
| `svg/` | Os 5 slides como SVG vetorial 1920×1080, com texto editável e logos embutidos |
| `preview/` | Renders PNG (1280 px) de cada slide para conferência rápida |
| `assets/` | Logos originais extraídos do Keynote (SC Mais Inovação, Governo de SC, UNESC) |
| `build_slides.py` | Script que gera os SVGs a partir do conteúdo extraído do `.key` |

## Slides

1. `slide-1-calendario.svg` — Capa: CALENDÁRIO, visão geral dos 4 roteiros
2. `slide-2-roteiro-1.svg` — Roteiro 1 (Jun–Jul 2026): dia de lançamento e próximas datas
3. `slide-3-roteiro-2.svg` — Roteiro 2 (Jul–Set 2026): dia-modelo por público e demais datas
4. `slide-4-roteiro-3.svg` — Roteiro 3 (Nov 2026): pactuação da governança regional
5. `slide-5-roteiro-4.svg` — Roteiro 4 (Jan–Mar 2027): resultados e Ignition Startup

## Como obter o arquivo `.fig`

O formato `.fig` é binário e proprietário; o caminho suportado pelo Figma é
importar os vetores e salvar uma cópia local:

1. Abra o Figma (app desktop ou figma.com) e crie um arquivo de design.
2. Arraste os 5 SVGs de `svg/` para o canvas (ou `Shift+Cmd+K` / `Shift+Ctrl+K`).
   Cada slide entra como um frame 1920×1080 totalmente vetorial e editável.
3. Menu **Figma → File → Save local copy…** — isso gera o `.fig`.

> Fonte usada: **Inter** (pesos Regular/Bold/Extra Bold/Black), disponível por
> padrão no Figma. Os textos importam como camadas de texto editáveis.

## Identidade visual extraída do original

| Token | Valor |
|-------|-------|
| Verde claro (Roteiro 1) | `#ACCE56` |
| Verde escuro (Roteiro 2) | `#82993E` |
| Vermelho (Roteiro 3 / destaques) | `#DA3833` |
| Preto (Roteiro 4 / títulos) | `#141414` |
| Fundo de cartão | `#F4F4F2` |

Para regenerar os SVGs após editar conteúdo: `python3 build_slides.py`
(requer apenas a biblioteca padrão do Python).
