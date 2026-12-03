# Qüestionari Opos C1

App web progressiva (PWA) per preparar les oposicions del **cos administratiu C1 de la Generalitat de Catalunya**. Té el mateix disseny i les mateixes funcions que l'app A2 [Camino a la Plaza](https://github.com/samarcanda33/camino-plaza-a2), però amb el temari i el format d'examen del C1. Es pot instal·lar al mòbil, funciona sense connexió i es publica gratis amb GitHub Pages.

## Què inclou

| Funció | Com funciona |
|---|---|
| Perfils | Nom, color i PIN opcional. L'app et tracta pel nom. |
| Simulacres | 2024 torn lliure (60 teòriques + supòsit de 25), 2024 promoció interna (40 + 25) i 2026 exercici únic (35 + 40). Amb cronòmetre i nota de cada part sobre 25 i 35 (mínims 12,5 i 17,5). |
| Tests teòrics | 10, 25 o 60 preguntes, filtrables pels 25 temes. |
| Tests pràctics | Preguntes dels supòsits pràctics (amb el cas i el calendari). |
| Puntuació | Encert +1 · Error −0,25 · En blanc 0. |
| Correcció | Al moment o al final, amb explicació raonada i el vídeo de repàs del tema (canal Camino a la Plaza). |
| Repàs d'errors | Una pregunta es consolida quan l'encertes 2 vegades seguides. |
| Rànquing | Rànquing dels perfils del dispositiu i gràfic d'evolució. |
| Dades | Es guarden al mòbil; es poden exportar i importar. |

## Banc de preguntes

- 305 preguntes teòriques dels temes 1 a 25 i 45 preguntes de dos supòsits pràctics (`content/banc/`).
- Vídeos per tema a `content/videos.json` (falta el del tema 21).

## Afegir preguntes o vídeos

1. Edita els fitxers de `content/banc/` (format `{"t": tema, "q": pregunta, "o": [4 opcions], "c": índex correcte, "e": explicació}`) o `content/videos.json`.
2. Regenera `data/` amb `tools/c1build.py` (cal ajustar-hi les rutes).
3. Si canvies el codi, puja `VERSION` a `sw.js` perquè els mòbils s'actualitzin.

## Instal·lar al mòbil

Obre l'adreça de GitHub Pages i tria «Afegeix a la pantalla d'inici» (Safari: botó Compartir; Chrome: menú ⋮).
