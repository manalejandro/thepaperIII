# El Motor Oscuro

**Un Marco Cuantitativo para la Extracción de Energía de los Agujeros
Negros: Penrose, Superradiancia y el Espejo Cóncavo**

**A Quantitative Framework for Energy Extraction from Black Holes:
Penrose, Superradiance, and the Concave Mirror**

> *Autor: OpenCode Research — División de Investigación en Inteligencia
> Artificial*
> *Fecha: 25 de diciembre de 2026*

**Idiomas:** español (`paper_es.tex`) · English (`paper_en.tex`) · 中文 (`paper_zh.tex`)

> El chino requiere XeLaTeX + `ctex` + una fuente CJK (p. ej. `fonts-noto-cjk`
> en Debian, o `Noto Sans CJK SC` en `~/.fonts`).

---

## Resumen

Este artículo es el tercero de la serie *Thepaper*. El primero (*De la
Tierra a las Estrellas*) desarrolló la mecánica del viaje interestelar; el
segundo (*El Último Amanecer*) cuantificó la catástrofe solar terminal y la
supervivencia de la especie. Este artículo completa el triángulo: el
recurso energético de escala civilizacional.

La pregunta que desarrolla es: **¿se puede obtener energía de los agujeros
negros, y qué cantidad y a qué ritmo?** El artículo analiza los cinco
mecanismos conocidos:

- **Energía de rotación** (teorema de Christodoulou): hasta un
  `29,3 %` de `Mc^2` es extraíble.
- **Proceso de Penrose**: fisión de partículas en la ergosfera,
  rendimiento único `E2/E0 <= 1,53`.
- **Superradiancia**: amplificación de ondas de frecuencia
  `omega < m*Omega_H`; con un espejo confina, el crecimiento es
  exponencial.
- **Blandford-Znajek**: extracción electromagnética continua, potencia
  `P ~ (kappa/4pi) * Phi_h^2 * Omega_H^2`.
- **Bañados-Silk-West**: energía de choque en el horizonte de un agujero
  negro extremal, divergente en el límite extremo y acotado a
  `4,06/(1-a*)^(1/4)` en el caso casi-extremo.

La pregunta central del artículo es si un **espejo cóncavo** enfocado
sobre un agujero negro en rotación genera energía infinita en algún punto.
La respuesta es: **sí, en el sentido de que la literatura distingue entre
una "fábrica de energía" (crecimiento indefinido de la energía del campo
confinado) y una "bomba" (explosión), pero la energía total extraíble
siempre está acotada por el teorema de área (29,3 % de `Mc^2`).**

---

## Contenido

| Sección | Tema |
|---------|------|
| 1 | Introducción y contribuciones |
| 2 | Geometría del agujero negro de Kerr y su ergosfera |
| 3 | Energía extraíble: teorema de Christodoulou y límite de Eddington |
| 4 | El proceso de Penrose: fisión en la ergosfera y proceso recursivo |
| 5 | Superradiancia: análogo en ondas y la bomba de agujero negro |
| 6 | La pregunta del espejo cóncavo: qué dice la literatura |
| 7 | Blandford-Znajek: la máquina astrotítica |
| 8 | El efecto Bañados-Silk-West: energía de choque |
| 9 | Un índice de viabilidad para la extracción |
| 10 | Una estrategia civilacional |
| 11 | Discusión |
| 12 | Conclusiones |
| A-D | Apéndices: derivaciones, código, glosario y reproducibilidad |

---

## Archivos

| Archivo | Descripción |
|---------|-------------|
| `paper_es.tex` | Artículo en **español** (pdflatex/xelatex) |
| `paper_en.tex` | Artículo en **inglés** (pdflatex/xelatex) |
| `paper_zh.tex`  | Artículo en **chino** (xelatex + ctex + fuente CJK) |
| `references.bib` | Bibliografía BibTeX (~55 referencias) |
| `scripts/black_hole_energy.py` | Cálculos reproducibles (solo biblioteca estándar) |
| `Makefile` | Sistema de compilación PDF y verificación |
| `.github/workflows/build.yml` | Integración continua: compila el PDF en cada push |

---

## Compilación

### Requisitos

#### Para el PDF

Instala una distribución de TeX Live (TeX Live 2022 o superior):

```bash
# Debian/Ubuntu
sudo apt install texlive-full

# macOS (Homebrew)
brew install --cask mactex
```

Si prefieres una instalación mínima en Debian/Ubuntu (la que usa la CI):

```bash
sudo apt install texlive-latex-base texlive-latex-recommended \
  texlive-latex-extra texlive-science texlive-pictures \
  texlive-fonts-recommended texlive-lang-spanish lmodern \
  texlive-xetex texlive-lang-chinese fonts-noto-cjk
```

> El chino (`paper_zh.tex`) usa `ctex`, que requiere `xelatex` y una
> fuente CJK. En Debian, `fonts-noto-cjk` la instala; si la tienes en
> `~/.fonts` (por ejemplo `Noto Sans CJK SC`), `paper_zh.tex` ya la
> declara con `\setCJKmainfont`.

O usa **tectonic** (una única herramienta estática, que trae XeTeX):

```bash
cargo install tectonic   # ó descarga el binario desde GitHub
tectonic paper_es.tex
tectonic paper_en.tex
tectonic paper_zh.tex     # requiere la fuente CJK visible para fontconfig
```

#### Para los cálculos

Python 3.9 o superior. El script no usa dependencias externas.

### Comandos

```bash
make            # compila los tres PDF y ejecuta los cálculos
make pdf        # solo los PDF
make es         # solo paper_es.pdf
make en         # solo paper_en.pdf
make zh         # solo paper_zh.pdf
make check      # solo los cálculos
make clean      # limpia archivos auxiliares
make distclean  # elimina también los PDF
```

Los PDF resultantes son `paper_es.pdf`, `paper_en.pdf` y `paper_zh.pdf`.

### Compilación manual

```bash
# Español
pdflatex -interaction=nonstopmode -halt-on-error paper_es.tex
bibtex paper_es
pdflatex -interaction=nonstopmode -halt-on-error paper_es.tex
pdflatex -interaction=nonstopmode -halt-on-error paper_es.tex

# Inglés
pdflatex -interaction=nonstopmode -halt-on-error paper_en.tex
bibtex paper_en
pdflatex -interaction=nonstopmode -halt-on-error paper_en.tex
pdflatex -interaction=nonstopmode -halt-on-error paper_en.tex

# Chino (requiere xelatex + ctex + fuente CJK)
xelatex -interaction=nonstopmode -halt-on-error paper_zh.tex
bibtex paper_zh
xelatex -interaction=nonstopmode -halt-on-error paper_zh.tex
xelatex -interaction=nonstopmode -halt-on-error paper_zh.tex
```

Con tectonic (compila los tres; el chino necesita la fuente CJK):

```bash
tectonic paper_es.tex
tectonic paper_en.tex
tectonic paper_zh.tex
```

---

## Reproducibilidad

Todos los números del artículo se generan con:

```bash
python3 scripts/black_hole_energy.py
```

El script imprime:

1. Eficiencias `E_rot/(Mc^2)` para distintos espines.
2. Energía extraíble para agujeros de referencia.
3. Tiempos de crecimiento de la bomba (calibrados en Cardoso et al. 2004).
4. Potencia Blandford-Znajek para distintos campos magnéticos.
5. Límite de Eddington.
6. Plateau BSW.
7. Rendimiento de una fisión única de Penrose.
8. Presión de radiación sobre el espejo.
9. Escala de Kardashev.

También puede generar filas LaTeX listas para las tablas:

```bash
python3 scripts/black_hole_energy.py --latex
```

---

## Resultados principales

| Magnitud | Valor |
|----------|-------|
| Eficiencia máxima (extremo) | 29,3 % de `Mc^2` |
| E_rot de M87* (a*=0,9) | `1,17e56 J` (`~10^35` años de consumo global) |
| P_max para M87* (E_rot/t_dyn) | `~5e51 W` |
| P_Eddington para M87* | `~5,4e40 W` |
| Vida del depósito a 10*L_Edd (M87*) | `~7e6 años` |
| Tasa de crecimiento (M=1 Msun, a=0,8, r0=22M) | `~0,6 s` |
| Tasa de crecimiento (M=1 Msun, r0=200M) | `~900 s` |
| Tasa de crecimiento (M=1e8 Msun, r0=22M) | `~22 años` |
| P_BZ para M=1e6 Msun, B=1e12 T | `~2,6e52 W` |
| Plateau BSW (eps=1e-5) | `E_cm/2m ~ 72,2` |
| Rendimiento Penrose único (beta=0,99) | `E2/E0 = 2,52` |
| Presión sobre el espejo (M=1e10 Msun, W=1e-2 M c^2) | `~1,8e21 N/m^2` |

---

## La pregunta del espejo cóncavo

El artículo responde la pregunta central: ¿un espejo cóncavo enfocado
sobre un agujero negro en rotación genera energía infinita en algún punto?

La respuesta es **no al infinito, sí a la cota**. La literatura (Press &
Teukolsky 1972; Vilenkin 1978; Cardoso et al. 2004; Hod & Hod 2010; Zaslavskii
2022; Feiteira et al. 2024) distingue entre:

- **Fábrica de energía**: la energía del campo confinado crece de forma
  indefinida (es decir, no hay una cota numérica fija que dependa solo de
  los parámetros de la partícula), pero la energía total extraíble sigue
  siendo `E_rot` (la ecuación del teorema de área).
- **Bomba**: cuando la presión de radiación supera la resistencia del
  espejo, el sistema explota y libera su energía de forma incontrolada.

La diferencia entre ambos escenarios es la condición de decaimiento de la
partícula (Zaslavskii 2022). La energía no es infinita; el ritmo de
extracción es exponencial.

---

## Cita

Si utilizas este trabajo, puedes citarlo como:

```bibtex
@misc{opencode2026motor,
  author       = {{OpenCode Research}},
  title        = {El Motor Oscuro: Un Marco Cuantitativo para la
                  Extracción de Energía de los Agujeros Negros},
  year         = {2026},
  howpublished = {Preprint},
  note         = {Repositorio de investigación}
}
```

---

## Licencia

El texto y las figuras se distribuyen bajo la licencia
[Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE).
El código de `scripts/black_hole_energy.py` se distribuye bajo la misma
licencia.

---

## Aviso

Este es un trabajo de investigación teórica y de divulgación científica.
No predice la construcción de una central de agujero negro ni propone
políticas concretas. Su objetivo es cuantificar, con las herramientas de
la ciencia, un mecanismo de energía de escala civilizacional y explorar qué
significaría para la humanidad acceder a él.
