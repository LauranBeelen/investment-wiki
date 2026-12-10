# Raw capture: "Luxemburg", federal sheet on the effects of the double taxation agreement with Luxembourg, status 1 January 2022, with the Federal Tax Administration's web page for Luxembourg

- Part A, the sheet: "LUXEMBURG", "Stand 1. Januar 2022", by the State Secretariat for International Finance (Staatssekretariat für internationale Finanzfragen SIF, Sektion Bilaterale Steuerfragen und Doppelbesteuerung) in the Federal Department of Finance, in German, 2 pages as a PDF. File: https://www.estv.admin.ch/dam/de/sd-web/Nwmd7o6-UFCS/int-laender-luxemburg-de.pdf (Drive file id 1lHGdxEqLSxXNhnJQmZeVCn1sKIX_tEoj, 334,855 bytes, sha256 473b6c53d064ba072f246008827583713126ef1bd1ec6dcf41c6d3b69e683070). The PDF's own properties give the title "Steuerentlastungen auf Grund von Doppelbesteuerungsabkommen - Luxemburg", the author "Staatssekretariat für internationale Finanzfragen SIF", a creation date of 5 April 2022 and a date of change of 11 April 2022.
- Part B, the page that lists it: https://www.estv.admin.ch/de/luxemburg (342,976 bytes, sha256 ac0cf3ab09f1d1e64308c95dc58216e712129cb0e5805f7b05ad36bac3c8df96; the page says "Aktualisiert am 27. Nov. 2026"). It lists the sheet under "III. Übersicht über die Auswirkungen des Abkommens" as "Luxemburg" with the date 19 September 2022 (paragraph 43).
- Retrieved: 2026-12-10, both parts.
- Method, Part A: the characters of the PDF were taken with their positions (the Python library pdfplumber) and put into lines and numbered paragraphs by a script, as for the sheets on the United Kingdom, France, the Netherlands, Japan and Ireland. A space stands only where the file itself has a space character. Lines at the normal line spacing are one paragraph; a larger space starts a new one. A word divided at the end of a line is joined again (11 times, which is every line of the running text and the footnote that ends with a hyphen). Paragraph 19 runs from the foot of page 1 to the top of page 2 and is joined.
- Raised letters: the form's number is printed as "901" with the letters "bis" raised after it, in the contents and in section III. It is given here as "901bis" (paragraphs 7 and 23). Part B has the same number in one line (paragraph 45).
- Headings: the headings with Roman numbers are given as headings of the second level. Headings carry no paragraph number. The line "Übersicht über die Auswirkungen des Abkommens", which is printed as a title above section I, is paragraph 8. The three numbered remarks of section II keep their number at the start of the paragraph. The line "Entlastung / Rückerstattung der luxemburgischen Quellensteuer auf Dividenden:", which stands above the two paragraphs of section III, is paragraph 22.
- The contents (page 1, paragraphs 4 to 7): each entry is one paragraph. Two entries have a page number in the print, given here after an upright stroke. The entry "Formular 901bis" has none, and the file of two pages does not contain the form.
- The table (page 1, paragraphs 9 to 18) has seven columns: kind of income; Luxembourg tax, its name; rate in percent; relief by the agreement by, in percent; to, in percent; procedure; remarks under number. Each row is one numbered paragraph with the cells between upright strokes; a cell that is empty in the print is empty here, and a cell with a hyphen has the hyphen. The heading is printed in two lines: "luxemburgische Steuer" stands above "Bezeichnung" and "Satz %", "Entlastung durch Abkommen" above the three columns from "um %" to "Verfahren", and "Bemerkungen" above "unter Ziff."; here each of the first two is put before the first column it stands above, with a colon, and the last two are one heading. The rows "Dividenden an:" and "Zinsen von:" are headings of the rows under them. In the column for the procedure, "Erstattung/" stands on the line of paragraph 11 and "Entlastung" on the line of paragraph 12; the table has no rules between its rows, and the two words can be read as one entry for both rows. In paragraph 18 the name of the tax is printed in two lines, "Einkommens-" and "steuer", and is joined here.
- Signs: the dash before five rows of the table is a character of a symbol font in the file. It is given here as "−".
- The footnote: the title carries a footnote call, shown here as {1}. The footnote stands at the foot of page 1, in a frame and in italics, and here as paragraph 26, the last of Part A, beginning "Fussnote 1:".
- Check, Part A: the letters and the digits of the capture, counted character by character, are the same as those of the PDF's characters less what is listed as dropped (2,918 letters and digits, 76 of them dropped), leaving aside the numbers in square brackets and the word "Fussnote" added here. The running text (paragraphs 19 to 25) is also in the same order as the lines of the PDF. A second extraction, by `pdftotext` without options, has the same letters and digits, counted character by character. The table was compared by eye with an image of page 1.
- Dropped, Part A: at the foot of page 1 the office's name and "www.sif.admin.ch"; on both pages the file mark "047 \ COO", and on page 2 the page number "2/2". The federal logo is an image and is not captured. Bold and italic type, the wide spacing of the title's letters and underlining are not kept.
- Left as printed: "Zinsen ... wird als Dividende behandelt" in paragraph 20; "für dem betreffenden Vertragsstaat geleistete Arbeit" in paragraph 21; "Artikel 15 des Zinsbesteuerungsabkommens" in paragraph 19. The web addresses were not opened.
- Method, Part B: the page was downloaded and the text of its main part taken, one numbered paragraph for each paragraph or list item, with the page's own headings kept. Links, navigation, the page's own table of contents and the contact block at its end are dropped, and so are one line that reads "Formular als Drucksache bestellen" and one that reads "Snapform Viewer". The page's heading itself, "Luxemburg", is not given a number. In many entries the first words are the label of a link, often a number in the compilation of federal law, and the description follows. An entry for a file ends with the file's type, size and date as the page shows them.
- Reading aid: the numbers in square brackets were added at capture and are not in the originals. Part A: 1 to 3 the letterhead, title and status, 4 to 7 the contents, 8 the title of the overview, 9 to 18 the table of section I (dividends 10 to 13, interest 14 to 16, licence fees 17, pensions 18), 19 to 21 the three remarks of section II, 22 to 24 section III on the procedure, 25 section IV, a pointer to the leaflet DA-M, 26 the footnote. Part B: 27 to 45, with the agreement and its two additional agreements at 28 to 33, the sheet at 43 and the forms at 44 and 45.
- Not captured: the agreement of 21 January 1993 and the additional agreements of 2009 and 2012 that amend it; the Luxembourg form 901bis that the sheet names; the leaflet DA-M, which is a source of its own in this wiki; versions in other languages, which were not looked for.
- Language: the text is German. It is left as it is. Nothing here is translated.

Everything below this line is the text as published, unedited apart from what is listed above.

---

# Part A. The sheet "Luxemburg", status 1 January 2022

[1] Eidgenössisches Finanzdepartement EFD
Staatssekretariat für internationale Finanzfragen SIF
Sektion Bilaterale Steuerfragen und Doppelbesteuerung

[2] LUXEMBURG{1}

[3] Stand 1. Januar 2022

[4] Inhalt

[5] Übersicht über die Auswirkungen des Abkommens | 1

[6] Anrechnung ausländischer Quellensteuern (vgl. Bemerkung unter Ziffer IV) | 2

[7] Formular 901bis

[8] Übersicht über die Auswirkungen des Abkommens

## I. Ausmass der Entlastungen

[9] Art der Einkünfte | luxemburgische Steuer: Bezeichnung | Satz % | Entlastung durch Abkommen: um % | auf % | Verfahren | Bemerkungen unter Ziff.

[10] Dividenden an: |  |  |  |  |  | 

[11] − Gesellschaft mit Beteiligung von 10 % | Quellensteuer | 15 | 15 | 0 | Erstattung/ | II 1

[12] − Vorsorgeeinrichtung | Quellensteuer | 15 | 15 | 0 | Entlastung | II 1

[13] − übrige | Quellensteuer | 15 | - | 15 |  | 

[14] Zinsen von: |  |  |  |  |  | 

[15] − Anleihen und Bankeinlagen | - | - | - | 10 | - | 

[16] − übrige | - | - | - | 0 | - | II 2

[17] Lizenzgebühren | - | - | - | 0 |  | 

[18] Pensionen und Renten | Einkommenssteuer | - | voll | 0 | Befreiung | II 3

## II. Besonderheiten

[19] 1. Die volle Rückerstattung der luxemburgischen Steuer auf Dividenden wird schweizerischen Kapitalgesellschaften gewährt, die an mindestens 10 % des Grundkapitals der dividendenzahlenden Gesellschaft beteiligt sind, unter der Bedingung, dass diese Beteiligung vor der Bezahlung der Dividenden während mindestens 2 Jahren ununterbrochen gehalten wurde. Bei einer Haltedauer unter 2 Jahren ist eine Reduktion auf 5 % anwendbar. Ab 1.7.2005 erlaubt die Anwendung von Artikel 15 des Zinsbesteuerungsabkommens unter gewissen Bedingungen die vollständige Reduktion der luxemburgischen Quellensteuer auf Dividenden von qualifizierten Beteiligungen von 25 % des Kapitals.

[20] 2. Zinsen von Gewinnobligationen und anderen hybriden Finanzierungsinstrumenten, deren Verzinsung vom Gewinn des Schuldners abhängig ist, wird als Dividende behandelt.

[21] 3. Pensionen und Renten aus öffentlich-rechtlichen Quellen für dem betreffenden Vertragsstaat geleistete Arbeit können nur im Quellenstaat besteuert werden, sofern der Empfänger nicht die Nationalität seines Ansässigkeitsstaates hat (Art. 18 und 19 Abs. 2 des Abkommens).

## III. Verfahren

[22] Entlastung / Rückerstattung der luxemburgischen Quellensteuer auf Dividenden:

[23] Anträge auf Entlastung oder Rückerstattung können mit Formular 901bis (abrufbar auf der Internetpräsenz der luxemburgischen Steuerbehörde http://www.impotsdirects.public.lu) gestellt werden.

[24] Anträge auf Entlastung müssen dem Schuldner vor der ersten Ausschüttung der Dividenden des betreffenden Jahres zugehen, Rückerstattungsanträge spätestens am 31. Dezember des Jahres, das auf die Ausschüttung der Dividenden folgt.

## IV. Besondere Entlastungen von den schweizerischen Steuern

[25] Vgl. Ausführungen zur Anrechnung ausländischer Quellensteuern (Merkblatt DA-M). https://www.estv.admin.ch/estv/de/home/verrechnungssteuer/fachinformationen/merkblaetter.html

[26] Fussnote 1: Die Daten und Informationen in diesem Dokument dienen ausschliesslich informativen Zwecken, ohne jegliche Garantie seitens der Schweizerischen Eidgenossenschaft für deren Richtigkeit. Dieses Dokument wird periodisch aktualisiert, verbindlich bleiben jedoch einzig die gesetzlichen Bestimmungen, namentlich jene der Doppelbesteuerungsabkommen. Insbesondere in Bezug auf Informationen über das interne Recht des Partnerstaats (beispielsweise Quellensteuertarife und Fristen für die Rückerstattung etc.) sind die Steuerpflichtigen gehalten, die Informationen direkt mit den zuständigen Behörden des Partnerstaats zu prüfen.

---

# Part B. The tax administration's page for Luxembourg ("Luxemburg")

[27] Hier finden Sie das von der Schweiz mit Luxemburg abgeschlossene Doppelbesteuerungsabkommen sowie weitere staatenbezogene Veröffentlichungen.

## I. Abkommen des Bundes

### 1. Abkommen von 1993

[28] SR 0.672.951.81 / AS 1994 333 Abkommen zwischen der Schweizerischen Eidgenossenschaft und dem Grossherzogtum von Luxemburg zur Vermeidung der Doppelbesteuerung auf dem Gebiet der Steuern vom Einkommen und vom Vermögen vom 21. Januar 1993

[29] In Kraft getreten: 19. Februar 1994

### 2. Zweites Zusatzabkommen von 2012

[30] AS 2013 2469 Zweites Zusatzabkommen zur Änderung des Abkommens vom 21. Januar 1993 zwischen der Schweizerischen Eidgenossenschaft und dem Grossherzogtum von Luxemburg zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen, in der durch das Zusatzabkommen vom 25. August 2009 sowie dem dazugehörigen Protokoll geänderten Fassung

[31] Abgeschlossen am 11. Juli 2012 In Kraft getreten am 11. Juli 2013

### 3. Erstes Zusatzabkommen von 2009

[32] AS 2010 5693 Zusatzabkommen zwischen der Schweizerischen Eidgenossenschaft und dem Grossherzogtum von Luxemburg zur Änderung des Abkommens vom 21. Januar 1993 zwischen der Schweizerischen Eidgenossenschaft und dem Grossherzogtum von Luxemburg zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen vom 25. August 2009

[33] In Kraft getreten: 19. November 2010

## II. Botschaft und Genehmigungsbeschluss

### 1. Zweites Zusatzabkommen von 2012

[34] BBl 2011 3749 Botschaft zur Ergänzung der am 18. Juni 2010 von der Schweizerischen Bundesversammlung genehmigten Doppelbesteuerungsabkommen vom 6. April 2011

[35] AS 2013 2467 Bundesbeschluss über eine Ergänzung des Doppelbesteuerungsabkommens zwischen der Schweiz und Luxemburg vom 23. Dezember 2011

[36] Ratifikation durch Notenaustausch: 11. Juli 2013

### 2. Erstes Zusatzabkommen von 2009

[37] BBl 2010 1189 Botschaft zur Genehmigung eines Zusatzabkommens zur Änderung des Doppelbesteuerungsabkommens zwischen der Schweiz und Luxemburg vom 20. Januar 2010

[38] AS 2010 5691 Bundesbeschluss über die Genehmigung eines Zusatzabkommens zur Änderung des Doppelbesteuerungsabkommens zwischen der Schweiz und Luxemburg vom 18. Juni 2010

[39] Ratifikation durch Notenaustausch: 19. November 2010

### 3. Abkommen von 1993

[40] BBl 1993 I 1534 Botschaft über ein Doppelbesteuerungsabkommen mit Luxemburg vom 8. März 1993

[41] AS 1994 332 Bundesbeschluss (Genehmigung) vom 29. November 1993

[42] Austausch der Ratifikationsurkunden: 20. Januar 1994

## III. Übersicht über die Auswirkungen des Abkommens

[43] Luxemburg PDF 334.86 kB 19. September 2022

## IV. Formulare

### Antrag auf Rückerstattung der schweizerischen Verrechnungssteuer für Berechtigte mit Wohnsitz im Ausland

[44] 79 - Luxemburg QDF 145.76 kB 7. September 2026

### Antrag auf Rückerstattung der ausländischen Quellensteuer für Berechtigte mit Wohnsitz in der Schweiz

[45] 901bis - Antrag auf Ermässigung oder auf Rückerstattung der luxemburgischen Abzugsteuer auf Dividenden
