# Lokale Änderungen an den deutschen kanonischen Inhalten

Stand: 6. Dezember 2026.

## Zweck und Ausgangslage

`review/de/main` ist die Referenz für die deutschen Inhalte. In unserem
Canonical wurden jedoch nach dem letzten Import auch lokale Korrekturen
vorgenommen. Dieses Dokument beschreibt die 23 betroffenen Objekte, damit
die Korrekturen in der deutschen Review-Quelle geprüft und gegebenenfalls
übernommen werden können. Es ersetzt keine Freigabe durch die Reviewer.

Verglichene Stände im Repository `USKA-FOS/50ohm-contents-ch`:

- Letzter akzeptierter deutscher Quellstand vom 5. Oktober 2026:
  `8e5925e10df365fc226cc93562d9ed548061b5aa`.
- Für diesen Import eingefrorener Stand von `review/de/main`:
  `f125dc9286b70649ca5be0f3a1a6494d85d2f3be`.
- Kanonischer Stand vor dem Import:
  `bb61575896861a77c5733e31015f4d5a5ec8ff7d`.

Bei allen 23 Objekten hat sich die betreffende deutsche Quelldatei zwischen
diesen beiden Quellständen nicht geändert. Die Abweichung entstand lokal,
nicht durch neue Review-Änderungen. Für den aktuellen Import hat ISQ ausdrücklich
angeordnet, diese Objekte auszunehmen und die übrigen Änderungen zu importieren.
Die langfristige Behandlung wird durch die Übernahme in die Review-Quelle geklärt.

Die folgenden Angaben beschreiben Quellcodeänderungen; Metadaten des Canonical
und französische/italienische Übersetzungen sind kein Gegenstand dieses Dokuments.

## 1. Zeichnungen: überflüssige Semikolons

Lokaler Korrekturcommit: `909faf8e7`.

| Zeichnungsnummern | Änderung im Canonical gegenüber der Review-Quelle |
|---|---|
| 36, 38, 52, 53, 55, 56, 57, 75, 526, 527, 627, 880 | Semikolon nach `\tikzstyle{help lines}=[…]` entfernt. |
| 490 | Dasselbe Semikolon sowie ein zweites Semikolon nach einem bereits abgeschlossenen Zeichenpfad entfernt. |
| 578, 580, 586, 587, 588 | Je vier Semikolons nach `\swr`, `\pwr`, `\vol` und `\qrg` entfernt. Diese Makros schliessen ihre internen Zeichenbefehle bereits selbst ab. |
| 952 | Semikolon nach `\pgfresetboundingbox` entfernt. |

Es wurden insgesamt 35 überflüssige Semikolons entfernt. Ziel war die Beseitigung
von LuaLaTeX-Meldungen über ein fehlendes Zeichen `;` in `nullfont`: diese
Semikolons wurden ausserhalb des eigentlichen Zeichenbefehls als Text behandelt.

Vorhandene Prüfnachweise unter `review/drawing_localization/2026-10-25/`
dokumentieren identische extrahierte Texte und Seitenraster für 29 betroffene
Fragen in DE/FR/IT und den Rückgang der 57 zugehörigen Zeichenwarnungen auf null.
Die SVGs wurden anschliessend aus den bereinigten TeX-Dateien neu erzeugt.
Ihre Bytes unterscheiden sich deshalb ebenfalls von der Review-Quelle; es
handelt sich nicht um eine zusätzliche inhaltliche Bildkorrektur. Für dieses
Dokument wurde keine erneute Kompilation durchgeführt.

Die Änderungen sollten anhand der TeX-Dateien geprüft werden; ein SVG-Vergleich
allein zeigt die Ursache nicht. Werden die TeX-Korrekturen übernommen, sind auch
die zugehörigen SVGs zu berücksichtigen.

## 2. Abschnitt `netzgeraet_1`

Kanonische ID: `sc_e2401fb6ada2`. Commit: `b203f5db0`.

Die fest codierte Domain wurde aus einem Link auf die Abbildung entfernt:

```text
Review-Quelle:
https://50ohm.uska.ch/50ohm_review_de/NE_netzgeraet_1.html#ref_n_schutzkontakt

Canonical:
/50ohm_review_de/NE_netzgeraet_1.html#ref_n_schutzkontakt
```

Der Begleittext ist unverändert. Der kanonische Link ist relativ zum Serverroot,
nicht relativ zur aktuellen Seite. Er enthält weiterhin den alten Review-Pfad
`50ohm_review_de`; die Änderung ist daher keine vollständige Lösung für beliebige
Publikationspfade oder Sprachen.

## 3. Abschnitt `reihe_parallel_kondensator`

Kanonische ID: `sc_e0d436170f7a`. Commit: `340ade0f1`.

In einer mit `%` kommentierten Zeile wurde `\nano\farard` zu `\nano\farad`
korrigiert. Betroffen ist die Beispielkapazität von 15 nF. Die Zeile gehört
nicht zum veröffentlichten Fliesstext; die Änderung behebt einen Makro-Tippfehler.

## 4. Abschnitt `sprachsignale`

Kanonische ID: `sc_7eab3bcc63c6`. Commit: `8c1e97bcb`.

Nach der vollständigen Definition von *Modulationssignal* enthält die Quelle
einen beschädigten Anschluss (`bezeichnet.lisch]`), eine Wiederholung der
Beschreibung des Sprachspektrums und eine abgebrochene letzte Zeile
(`… ein genutzter Frequenzberei`).

Im Canonical endet der Abschnitt nach der vollständigen Definition:

> Dieses beispielhafte Sprachsignal werden wir verwenden, um Träger zu modulieren. Ein Signal, mit dem ein Träger moduliert wird, wird als *Modulationssignal* bezeichnet.

Es wurde ausschliesslich der beschädigte beziehungsweise doppelte Schlussteil
entfernt. Die vorangehende vollständige Erklärung des Sprachspektrums bleibt
erhalten. Die Korrektur ist als DD-S01 in der akzeptierten DARCdown-Prüfung
unter `review/technical_format/2026-10-17/` dokumentiert.

## 5. Lösung `AF428`

Kanonische ID: `s_63d4bd39b4f5`. Commit: `340ade0f1`.

Vier Vorkommen von `\decibelmilliwatt` innerhalb von `\qty` wurden durch
`\text{dBm}` ersetzt: bei −5 dBm, bei 43 dBm und bei beiden Operanden der
Verstärkungsberechnung. Zahlenwerte, Einheit im sichtbaren Text und Rechnung
wurden nicht geändert. Die Änderung betrifft die technische Darstellung
beziehungsweise Verarbeitung des Einheitenmakros, keine neue Sachinformation.

## Anhang: genaue Textänderungen

In den folgenden Diffs bedeutet `-` die Review-Quelle und `+` den Canonical.
Die Quellpfade gelten für die Review-Branch; der Zielpfad nennt die dazugehörige
kanonische Datei. SVG-Dateien werden nicht als XML-Diff abgedruckt, da sie aus
den oben beschriebenen TeX-Korrekturen neu erzeugt wurden.

### `36` — `dr_058ac7499a64`

```diff
--- contents/drawings/36.tex
+++ canonical/drawings/dr_058ac7499a64/36.de.tex
@@ -2,7 +2,7 @@
 % Year: 2020
 % TJ301, TJ302
 \begin{circuitikz}[step=\getDarcImageFactor cm]
-    \tikzstyle{help lines}=[black];
+    \tikzstyle{help lines}=[black]
     \draw[style=help lines] (0,-3) grid (8,3);
     \draw[ultra thick, black] (0,0) sin (2,3) cos (4,0) sin (6,-3) cos (8,0);
 \end{circuitikz}
```

### `38` — `dr_9e96ab1c4f2e`

```diff
--- contents/drawings/38.tex
+++ canonical/drawings/dr_9e96ab1c4f2e/38.de.tex
@@ -2,7 +2,7 @@
 % Year: 2020
 % TF410, TF411
 \begin{circuitikz}[step=\getDarcImageFactor cm]
-    \tikzstyle{help lines}=[black];
+    \tikzstyle{help lines}=[black]
     \draw[style=help lines] (0,-4) grid (6,3);
     \draw[ultra thick, black]
          (0.8,-4)
```

### `490` — `dr_fbb9743f9445`

```diff
--- contents/drawings/490.tex
+++ canonical/drawings/dr_fbb9743f9445/490.de.tex
@@ -7,7 +7,7 @@
         transistors/scale=\getDarcImageFactor,
         diodes/scale=\getDarcImageFactor,
     }
-    \tikzstyle{help lines}=[black];
+    \tikzstyle{help lines}=[black]
     \draw[style=help lines] (0,-3) grid (7,3);
     \draw[rounded corners=3mm, ultra thick, black] (0,1) -- (0.7,2.15)
     [rounded corners=0mm] -- (2,1)
@@ -25,7 +25,7 @@
         \draw (init) ++(3,0) node[npn, name=T1, tr circle, rotate=90] {} ++(0,0);
         \draw (init) node[ocirc, name=in1]{} ++(0,0) -- ++(1,0) coordinate(r1a)
         to [R={\qty{470}{\ohm}}, *-*] ++(0,-2) coordinate(r1b) 
-        to [zD-,l=\qty{5,6}{\V}, -*, invert] ++(0,-2) coordinate(zdb);		;
+        to [zD-,l=\qty{5,6}{\V}, -*, invert] ++(0,-2) coordinate(zdb);
         \draw (init)++(0,-4) node[ocirc, name=ingnd]{} ++(0,0) -- (zdb);
         \draw (r1a) -- (T1.C);
         \draw (zdb) -- ++(2,0) coordinate(c1a) to [eC, l_=\qty{47}{\micro\F}, invert, *-*] ++(0,2) coordinate(c1b) -- (T1.B);
```

### `52` — `dr_0e455aa883b2`

```diff
--- contents/drawings/52.tex
+++ canonical/drawings/dr_0e455aa883b2/52.de.tex
@@ -1,7 +1,7 @@
 % Author: Dr. Matthias Jung, DL9MJ
 % Year: 2020
 \begin{circuitikz}[step=\getDarcImageFactor cm]
-    \tikzstyle{help lines}=[black];
+    \tikzstyle{help lines}=[black]
     \draw[style=help lines] (0,-3) grid (7,3);
     \draw[ultra thick, black] (0,0) sin (1,2) cos (2,0) sin (3,-2) cos (4,0) sin (5,2) cos (6,0) sin (7,-2);
     \node[anchor=north east]            at (7,-3) {\qty{5}{\milli\second}/Div.};
```

### `526` — `dr_031732aa0426`

```diff
--- contents/drawings/526.tex
+++ canonical/drawings/dr_031732aa0426/526.de.tex
@@ -1,7 +1,7 @@
 % Author: Dr. Matthias Jung, DL9MJ
 % Year: 2020
 \begin{circuitikz}[step=\getDarcImageFactor cm]
-    \tikzstyle{help lines}=[black];
+    \tikzstyle{help lines}=[black]
     \draw[style=help lines, thin] (0,0) grid (7,5);
 
     \def\x{1.25} % Zu lang
```

### `527` — `dr_5dfc13e95c43`

```diff
--- contents/drawings/527.tex
+++ canonical/drawings/dr_5dfc13e95c43/527.de.tex
@@ -1,7 +1,7 @@
 % Author: Dr. Matthias Jung, DL9MJ
 % Year: 2020
 \begin{circuitikz}[step=\getDarcImageFactor cm]
-    \tikzstyle{help lines}=[black];
+    \tikzstyle{help lines}=[black]
     \draw[style=help lines, thin] (0,0) grid (7,5);
 
     %\def\x{1.25} % Zu lang
```

### `53` — `dr_146a01eb3de2`

```diff
--- contents/drawings/53.tex
+++ canonical/drawings/dr_146a01eb3de2/53.de.tex
@@ -1,7 +1,7 @@
 % Author: Dr. Matthias Jung, DL9MJ
 % Year: 2020
 \begin{circuitikz}[step=\getDarcImageFactor cm]
-    \tikzstyle{help lines}=[black];
+    \tikzstyle{help lines}=[black]
     \draw[style=help lines] (0,-3) grid (7,3);
     \draw[ultra thick, black] (0,0) sin (1,2) cos (2,0) sin (3,-2) cos (4,0) sin (5,2) cos (6,0) sin (7,-2);
     \node[anchor=north east]            at (7,-3) {\qty{3}{\micro\second}/Div.};
```

### `55` — `dr_f59f1597f9d9`

```diff
--- contents/drawings/55.tex
+++ canonical/drawings/dr_f59f1597f9d9/55.de.tex
@@ -1,7 +1,7 @@
 % Author: Dr. Matthias Jung, DL9MJ
 % Year: 2020
 \begin{circuitikz}[step=\getDarcImageFactor cm]
-    \tikzstyle{help lines}=[black];
+    \tikzstyle{help lines}=[black]
     \draw[style=help lines] (0,-3) grid (7,3);
     \draw[ultra thick, black] (0,0) sin (1,2) cos (2,0) sin (3,-2) cos (4,0) sin (5,2) cos (6,0) sin (7,-2);
     \node[anchor=north east]            at (7,-3) {\qty{0,03}{\micro\second}/Div.};
```

### `56` — `dr_9db7520bd29c`

```diff
--- contents/drawings/56.tex
+++ canonical/drawings/dr_9db7520bd29c/56.de.tex
@@ -1,7 +1,7 @@
 % Author: Dr. Matthias Jung, DL9MJ
 % Year: 2020
 \begin{circuitikz}[step=\getDarcImageFactor cm]
-    \tikzstyle{help lines}=[black];
+    \tikzstyle{help lines}=[black]
     \draw[style=help lines] (0,-3) grid (7,3);
     \draw[ultra thick, black] (0,0) sin (1,2) cos (2,0) sin (3,-2) cos (4,0) sin (5,2) cos (6,0) sin (7,-2);
     \node[anchor=north east]            at (7,-3) {\qty{5}{\milli\second}/Div.};
```

### `57` — `dr_9c4ab0a8c1e2`

```diff
--- contents/drawings/57.tex
+++ canonical/drawings/dr_9c4ab0a8c1e2/57.de.tex
@@ -1,7 +1,7 @@
 % Author: Dr. Matthias Jung, DL9MJ
 % Year: 2020
 \begin{circuitikz}[step=\getDarcImageFactor cm]
-    \tikzstyle{help lines}=[black];
+    \tikzstyle{help lines}=[black]
     \draw[style=help lines] (0,-3) grid (8,3);
     \draw[rounded corners=3mm, ultra thick, black] (0,-2) -- (1,-2) -- (2,2) -- (5,2) -- (6,-2) -- (8,-2);
     \node[] at (7,-3.5) {50\,\textmu s/Div.};
```

### `578` — `dr_891459c1602b`

```diff
--- contents/drawings/578.tex
+++ canonical/drawings/dr_891459c1602b/578.de.tex
@@ -151,10 +151,10 @@
 	\draw[very thick] (0,4) -- (\darclw, 4);
 	\draw[very thick] (0,2) -- (\darclw, 2);
 
-	\swr{0.650*\darclw}{4.75}{0.950*\darclw}{4.75+1.5*\dist}{\swrval}{\ifthenelse{\boolean{labels}}{}{SWR}};
-	\pwr{0.050*\darclw}{4.75}{0.550*\darclw}{4.75+1.5*\dist}{\pwrval};
-	\vol{0.650*\darclw}{6.50}{0.950*\darclw}{6.50+1.5*\dist}{\volval};
-	\qrg{0.050*\darclw}{7.00};
+	\swr{0.650*\darclw}{4.75}{0.950*\darclw}{4.75+1.5*\dist}{\swrval}{\ifthenelse{\boolean{labels}}{}{SWR}}
+	\pwr{0.050*\darclw}{4.75}{0.550*\darclw}{4.75+1.5*\dist}{\pwrval}
+	\vol{0.650*\darclw}{6.50}{0.950*\darclw}{6.50+1.5*\dist}{\volval}
+	\qrg{0.050*\darclw}{7.00}
 	\mdl{USB}{\ifthenelse{\boolean{tx}}{TX}{RX}};
 
 	\ifthenelse{\boolean{tx}}{ }{%
```

### `580` — `dr_492efcf7212d`

```diff
--- contents/drawings/580.tex
+++ canonical/drawings/dr_492efcf7212d/580.de.tex
@@ -151,10 +151,10 @@
 	\draw[very thick] (0,4) -- (\darclw, 4);
 	\draw[very thick] (0,2) -- (\darclw, 2);
 
-	\swr{0.650*\darclw}{4.75}{0.950*\darclw}{4.75+1.5*\dist}{\swrval}{\ifthenelse{\boolean{labels}}{}{SWR}};
-	\pwr{0.050*\darclw}{4.75}{0.550*\darclw}{4.75+1.5*\dist}{\pwrval};
-	\vol{0.650*\darclw}{6.50}{0.950*\darclw}{6.50+1.5*\dist}{\volval};
-	\qrg{0.050*\darclw}{7.00};
+	\swr{0.650*\darclw}{4.75}{0.950*\darclw}{4.75+1.5*\dist}{\swrval}{\ifthenelse{\boolean{labels}}{}{SWR}}
+	\pwr{0.050*\darclw}{4.75}{0.550*\darclw}{4.75+1.5*\dist}{\pwrval}
+	\vol{0.650*\darclw}{6.50}{0.950*\darclw}{6.50+1.5*\dist}{\volval}
+	\qrg{0.050*\darclw}{7.00}
 	\mdl{USB}{\ifthenelse{\boolean{tx}}{TX}{RX}};
 
 	\ifthenelse{\boolean{tx}}{ }{%
```

### `586` — `dr_06b1dc0b86f0`

```diff
--- contents/drawings/586.tex
+++ canonical/drawings/dr_06b1dc0b86f0/586.de.tex
@@ -151,10 +151,10 @@
 	\draw[very thick] (0,4) -- (\darclw, 4);
 	\draw[very thick] (0,2) -- (\darclw, 2);
 
-	\swr{0.650*\darclw}{4.75}{0.950*\darclw}{4.75+1.5*\dist}{\swrval}{\ifthenelse{\boolean{labels}}{}{SWR}};
-	\pwr{0.050*\darclw}{4.75}{0.550*\darclw}{4.75+1.5*\dist}{\pwrval};
-	\vol{0.650*\darclw}{6.50}{0.950*\darclw}{6.50+1.5*\dist}{\volval};
-	\qrg{0.050*\darclw}{7.00};
+	\swr{0.650*\darclw}{4.75}{0.950*\darclw}{4.75+1.5*\dist}{\swrval}{\ifthenelse{\boolean{labels}}{}{SWR}}
+	\pwr{0.050*\darclw}{4.75}{0.550*\darclw}{4.75+1.5*\dist}{\pwrval}
+	\vol{0.650*\darclw}{6.50}{0.950*\darclw}{6.50+1.5*\dist}{\volval}
+	\qrg{0.050*\darclw}{7.00}
 	\mdl{USB}{\ifthenelse{\boolean{tx}}{TX}{RX}};
 
 	\ifthenelse{\boolean{tx}}{ }{%
```

### `587` — `dr_027c89feddc8`

```diff
--- contents/drawings/587.tex
+++ canonical/drawings/dr_027c89feddc8/587.de.tex
@@ -151,10 +151,10 @@
 	\draw[very thick] (0,4) -- (\darclw, 4);
 	\draw[very thick] (0,2) -- (\darclw, 2);
 
-	\swr{0.650*\darclw}{4.75}{0.950*\darclw}{4.75+1.5*\dist}{\swrval}{\ifthenelse{\boolean{labels}}{}{SWR}};
-	\pwr{0.050*\darclw}{4.75}{0.550*\darclw}{4.75+1.5*\dist}{\pwrval};
-	\vol{0.650*\darclw}{6.50}{0.950*\darclw}{6.50+1.5*\dist}{\volval};
-	\qrg{0.050*\darclw}{7.00};
+	\swr{0.650*\darclw}{4.75}{0.950*\darclw}{4.75+1.5*\dist}{\swrval}{\ifthenelse{\boolean{labels}}{}{SWR}}
+	\pwr{0.050*\darclw}{4.75}{0.550*\darclw}{4.75+1.5*\dist}{\pwrval}
+	\vol{0.650*\darclw}{6.50}{0.950*\darclw}{6.50+1.5*\dist}{\volval}
+	\qrg{0.050*\darclw}{7.00}
 	\mdl{USB}{\ifthenelse{\boolean{tx}}{TX}{RX}};
 
 	\ifthenelse{\boolean{tx}}{ }{%
```

### `588` — `dr_377d9355b400`

```diff
--- contents/drawings/588.tex
+++ canonical/drawings/dr_377d9355b400/588.de.tex
@@ -151,10 +151,10 @@
 	\draw[very thick] (0,4) -- (\darclw, 4);
 	\draw[very thick] (0,2) -- (\darclw, 2);
 
-	\swr{0.650*\darclw}{4.75}{0.950*\darclw}{4.75+1.5*\dist}{\swrval}{\ifthenelse{\boolean{labels}}{}{SWR}};
-	\pwr{0.050*\darclw}{4.75}{0.550*\darclw}{4.75+1.5*\dist}{\pwrval};
-	\vol{0.650*\darclw}{6.50}{0.950*\darclw}{6.50+1.5*\dist}{\volval};
-	\qrg{0.050*\darclw}{7.00};
+	\swr{0.650*\darclw}{4.75}{0.950*\darclw}{4.75+1.5*\dist}{\swrval}{\ifthenelse{\boolean{labels}}{}{SWR}}
+	\pwr{0.050*\darclw}{4.75}{0.550*\darclw}{4.75+1.5*\dist}{\pwrval}
+	\vol{0.650*\darclw}{6.50}{0.950*\darclw}{6.50+1.5*\dist}{\volval}
+	\qrg{0.050*\darclw}{7.00}
 	\mdl{USB}{\ifthenelse{\boolean{tx}}{TX}{RX}};
 
 	\ifthenelse{\boolean{tx}}{ }{%
```

### `627` — `dr_c498a610c6c4`

```diff
--- contents/drawings/627.tex
+++ canonical/drawings/dr_c498a610c6c4/627.de.tex
@@ -1,7 +1,7 @@
 % Author: Dr. Matthias Jung, DL9MJ
 % Year: 2022
 \begin{circuitikz}[step=\getDarcImageFactor cm]
-    \tikzstyle{help lines}=[gray];
+    \tikzstyle{help lines}=[gray]
     \draw[style=help lines] (0,-3) grid (8,3);
     \draw (0,-3) rectangle (8,3);
     \draw[ultra thick, black] (0,0)
```

### `75` — `dr_f6c0f34633f6`

```diff
--- contents/drawings/75.tex
+++ canonical/drawings/dr_f6c0f34633f6/75.de.tex
@@ -1,7 +1,7 @@
 % Author: Dr. Matthias Jung, DL9MJ
 % Year: 2020
 \begin{circuitikz}[step=\getDarcImageFactor cm]
-    \tikzstyle{help lines}=[black];
+    \tikzstyle{help lines}=[black]
     \draw[style=help lines] (0,-3) grid (7,3);
     \draw[rounded corners=3mm, ultra thick, black] (0,1) -- (0.7,2.15)
     [rounded corners=0mm] -- (2,1)
```

### `880` — `dr_06d4aa56068c`

```diff
--- contents/drawings/880.tex
+++ canonical/drawings/dr_06d4aa56068c/880.de.tex
@@ -2,7 +2,7 @@
 % Year: 2024
 % Alternativbild für die Frage AD219
 \begin{circuitikz}[step=\getDarcImageFactor cm]
-    \tikzstyle{help lines}=[black];
+    \tikzstyle{help lines}=[black]
     \draw[style=help lines] (0,-4) grid (6,3);
     \draw[ultra thick, black]
          (0.85,-4)
```

### `952` — `dr_4c2d757adb3f`

```diff
--- contents/drawings/952.tex
+++ canonical/drawings/dr_4c2d757adb3f/952.de.tex
@@ -13,6 +13,6 @@
    \node (boundingB) at (axis cs:270,1) {};
    \end{polaraxis}
 
-   \pgfresetboundingbox;
+   \pgfresetboundingbox
    \useasboundingbox (boundingA|-top) rectangle (boundingB|-bottom);
 \end{tikzpicture}
```

### `netzgeraet_1` — `sc_e2401fb6ada2`

```diff
--- contents/sections/netzgeraet_1.md
+++ canonical/sections/sc_e2401fb6ada2/body.de.md
@@ -17,7 +17,7 @@
 
 ---
 Ein Netzgerät wird häufig mit einem **Stecker mit Schutzkontakt** an die Netzsteckdose angeschlossen. In der Schweiz werden dafür Stecksysteme nach
-*SN 441011* verwendet. Bei einer dreipoligen Steckdose sind die drei Anschlüsse für den *Aussenleiter (L)*, den *Neutralleiter (N)* und den *Schutzleiter (PE)* vorgesehen, wie in Abbildung [NE-10.3.2](https://50ohm.uska.ch/50ohm_review_de/NE_netzgeraet_1.html#ref_n_schutzkontakt) zu erkennen ist. Zwischen dem Aussenleiter L und dem Neutralleiter N liegt die Netzspannung von 230 V Wechselspannung an.
+*SN 441011* verwendet. Bei einer dreipoligen Steckdose sind die drei Anschlüsse für den *Aussenleiter (L)*, den *Neutralleiter (N)* und den *Schutzleiter (PE)* vorgesehen, wie in Abbildung [NE-10.3.2](/50ohm_review_de/NE_netzgeraet_1.html#ref_n_schutzkontakt) zu erkennen ist. Zwischen dem Aussenleiter L und dem Neutralleiter N liegt die Netzspannung von 230 V Wechselspannung an.
 
 Der Schutzkontakt des Steckers stellt beim Einstecken die Verbindung zum Schutzleiter PE der Steckdose her. „PE“ ist die Abkürzung für den englischen Begriff „protective earth“, also Schutzleiter bzw. Schutzerdung.
```

### `reihe_parallel_kondensator` — `sc_e0d436170f7a`

```diff
--- contents/sections/reihe_parallel_kondensator.md
+++ canonical/sections/sc_e0d436170f7a/body.de.md
@@ -89,7 +89,7 @@
 %
 %*ED 118:* Reihenschaltung von $\qty{22}{\nano\farad}$, $\qty{0,033}{\micro\farad} = \qty{33}{\nano\farad}$ und $\qty{15000}{\pico\farad} = \qty{15}{\nano\farad}$.
 %$\frac{1}{C_{\mathrm{ges}}} = \frac{1}{\qty{22}{\nano\farad}} + \frac{1}{\qty{33}{\nano\farad}} + \frac{1}{\qty{15}{\nano\farad}}$
-%Eigentlich muss man nicht rechnen, denn es gibt nur ein Ergebnis, das kleiner als $\qty{15}{\nano\farard}$ ist.
+%Eigentlich muss man nicht rechnen, denn es gibt nur ein Ergebnis, das kleiner als $\qty{15}{\nano\farad}$ ist.
 %*ED 120:* $\qty{50}{\micro\farad}$ 
 %*ED 122:* $C_2 = \qty{1}{\micro\farad}$ und $C_3 = \qty{1}{\micro\farad}$ in Parallelschaltung ergibt zusammen $\qty{2}{\micro\farad}$. Dazu $C_1 = \qty{2}{\micro\farad}$ in Reihe %ergibt die Hälfte , also $\qty{1}{\micro\farad}$.
 %
```

### `sprachsignale` — `sc_7eab3bcc63c6`

```diff
--- contents/sections/sprachsignale.md
+++ canonical/sections/sc_7eab3bcc63c6/body.de.md
@@ -21,6 +21,4 @@
 
 In der Abbildung [ref:n_sprachspektrum_beispiel] findet sich ein konkretes Beispiel. Es ist ein genutzter Frequenzbereich von $\qtyrange{300}{2700}{\hertz}$ abzulesen. Die "Breite" des Signals wird übrigens als Bandbreite bezeichnet und in Hertz ($\unit{\hertz}$) angegeben. Die Bandbreite beträgt in diesem Falle $\qty{2700}{\hertz}$ - $\qty{300}{\hertz}$ = $\qty{2400}{\hertz}$.
 
-Dieses beispielhafte Sprachsignal werden wir verwenden, um Träger zu modulieren. Ein Signal, mit dem ein Träger moduliert wird, wird als *Modulationssignal* bezeichnet.lisch] sehen wir die symbolische Darstellung eines Sprachspektrums. Auf der X-Achse von links nach rechts werden unterschiedliche Frequenzen dargestellt. Tiefe Töne mit kleineren Frequenzen finden sich weiter links als hohe Töne mit höheren Frequenzen, die weiter rechts zu finden sind. Auf der Y-Achse von unten nach oben ist die Lautsärke der jeweiligen Frequenz dargestellt, fachsprachlich nennen wir dies die Amplitude. Je weiter oben, umso lauter ist der Ton.
-
-In der Abbildung [ref:n_sprachspektrum_beispiel] findet sich ein konkretes Beispiel. Es ist ein genutzter Frequenzberei
+Dieses beispielhafte Sprachsignal werden wir verwenden, um Träger zu modulieren. Ein Signal, mit dem ein Träger moduliert wird, wird als *Modulationssignal* bezeichnet.
```

### `AF428` — `s_63d4bd39b4f5`

```diff
--- contents/solutions/AF428.md
+++ canonical/solutions/s_63d4bd39b4f5/body.de.md
@@ -2,14 +2,14 @@
 
 Am Eingang des Verstärkerzweigs liegen
 
-$P_\mathrm{in}=\qty{-5}{\decibelmilliwatt}$
+$P_\mathrm{in}=\qty{-5}{\text{dBm}}$
 
 an, am Ausgang
 
-$P_\mathrm{out}=\qty{43}{\decibelmilliwatt}$.
+$P_\mathrm{out}=\qty{43}{\text{dBm}}$.
 
 Damit beträgt die Gesamtverstärkung:
 
-$G=P_\mathrm{out}-P_\mathrm{in}=\qty{43}{\decibelmilliwatt}-\left(\qty{-5}{\decibelmilliwatt}\right)=\qty{48}{\decibel}$
+$G=P_\mathrm{out}-P_\mathrm{in}=\qty{43}{\text{dBm}}-\left(\qty{-5}{\text{dBm}}\right)=\qty{48}{\decibel}$
 
 Die Gesamtverstärkung des Sendezweigs beträgt somit $\qty{48}{\decibel}$.
```
