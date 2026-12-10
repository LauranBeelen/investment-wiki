# Raw capture: "Niederlande", federal sheet on the effects of the double taxation agreement with the Netherlands, status 1 January 2022, with the Federal Tax Administration's web page for the Netherlands

- Part A, the sheet: "NIEDERLANDE", "Stand 1. Januar 2022", by the State Secretariat for International Finance (Staatssekretariat für internationale Finanzfragen SIF, Sektion Bilaterale Steuerfragen und Doppelbesteuerung) in the Federal Department of Finance, in German, 2 pages as a PDF. File: https://www.estv.admin.ch/dam/de/sd-web/rwFxzn60mWTM/int-laender-niederlande-de.pdf (Drive file id 1AfP_cGei2W7pxUOcnwckDVoyMQT-NN_m, 336,575 bytes, sha256 6bb7192b18b554aed2c0d99598a5b1cb372f7737fd559c4e6060194e17ae3484). The PDF's own properties give the title "Steuerentlastungen auf Grund von Doppelbesteuerunsabkommen - Niederlande", the author "Staatssekretariat für internationale Finanzfragen SIF" and a creation date of 14 April 2022.
- Part B, the page that lists it: https://www.estv.admin.ch/de/niederlande (363,432 bytes, sha256 825db11ea20453ba298f2b97e6bc6639c9398b086835fa9cb6678557b30d9d76; the page says "Aktualisiert am 27. Nov. 2026"). It lists the sheet under "V. Übersicht über die Auswirkungen des Abkommens" as "Niederlande" with the date 19 September 2022 (paragraph 59).
- Retrieved: 2026-12-10, both parts.
- Method, Part A: the characters of the PDF were taken with their positions (the Python library pdfplumber) and put into lines and numbered paragraphs by a script, as for the sheets on the United Kingdom and France. A space stands only where the file itself has a space character. Lines at the normal line spacing are one paragraph; a larger space starts a new one. A word divided at the end of a line is joined again (12 times, which is every line that ends with a hyphen). Paragraph 21 runs from the foot of page 1 to the top of page 2 and is joined.
- Headings: the headings with Roman numbers are given as headings of the second level, and "1. Entlastung:" and "2. Erstattung:" in section III as the third. Headings carry no paragraph number. The line "Übersicht über die Auswirkungen des Abkommens", which is printed as a title above section I, is paragraph 9. The two numbered remarks of section II and the items "a." and "b." of section III keep their number or letter at the start of the paragraph.
- The contents (page 1, paragraphs 4 to 8): each entry is one paragraph. Two entries have a page number in the print, given here after an upright stroke. The two entries that name a form, "Formular R - NL 1 (810)" and "Formular R - NL 1 (810) a", have none, and the file of two pages does not contain those forms.
- The table (page 1, paragraphs 10 to 19) has seven columns: kind of income; Dutch tax, its name; rate in percent; relief by the agreement by, in percent; to, in percent; procedure; remarks under number. Each row is one numbered paragraph with the cells between upright strokes; a cell that is empty in the print is empty here, and a cell with a hyphen has the hyphen. The heading is printed in two lines: "niederländische Steuer" stands above "Bezeichnung" and "Satz %", "Entlastung durch Abkommen" above the three columns from "um %" to "Verfahren", and "Bemerkungen" above "unter Ziff."; here each of the first two is put before the first column it stands above, with a colon, and the last two are one heading. The rows "Dividenden an" and "Zinsen aus" are headings of the rows under them. The first cell of paragraph 13 is printed in two lines.
- Signs: the dash before five rows of the table is a character of a symbol font in the file. It is given here as "−".
- The footnote: the title carries a footnote call, shown here as {1}. The footnote stands at the foot of page 1, in a frame and in italics, and here as paragraph 29, the last of Part A, beginning "Fussnote 1:".
- Check, Part A: the letters and the digits of the capture, counted character by character, are the same as those of the PDF's characters less what is listed as dropped (3,809 letters and digits, 76 of them dropped), leaving aside the numbers in square brackets and the word "Fussnote" added here. The running text (paragraphs 20 to 28) is also in the same order as the lines of the PDF. A second extraction, by `pdftotext` without options, has the same letters and digits, counted character by character. The table was compared by eye with an image of page 1.
- Dropped, Part A: at the foot of page 1 the office's name and "www.sif.admin.ch"; on both pages the file mark "047 \ COO", and on page 2 the page number "2/2". The federal logo is an image and is not captured. Bold and italic type, the wide spacing of the title's letters and underlining are not kept; in paragraph 21 the print underlines "Pensionen" and "Sozialversicherungsrenten".
- Left as printed: "Einkommenssteuer" in paragraph 19 beside "Einkommensteuertarif" in paragraph 21; "Formular R - NL 1 (810)" in the contents beside "Formular R-NL 1 (810)" in paragraphs 26 and 27; "Die Erstattung ... kann ... zurückerstattet werden" in paragraph 25; "§ 15 des Zinsbesteuerungsabkommens" in paragraphs 24 and 27. The web addresses were not opened.
- Method, Part B: the page was downloaded and the text of its main part taken, one numbered paragraph for each paragraph or list item, with the page's own headings kept. Links, navigation, the page's own table of contents and the contact block at its end are dropped, and so are one line that reads "Formular als Drucksache bestellen" and one that reads "Snapform Viewer". The page's heading itself, "Niederlande", is not given a number. In many entries the first words are the label of a link, often a number in the compilation of federal law, and the description follows. An entry for a file ends with the file's type, size and date as the page shows them. Three entries are in English, with their spelling as on the page (paragraphs 51 to 53).
- Reading aid: the numbers in square brackets were added at capture and are not in the originals. Part A: 1 to 3 the letterhead, title and status, 4 to 8 the contents, 9 the title of the overview, 10 to 19 the table of section I (dividends 11 to 14, interest 15 to 17, licence fees 18, pensions 19), 20 and 21 the two remarks of section II, 22 to 27 section III on the procedure (relief at source 22 to 24, refund 25 to 27), 28 section IV, a pointer to the leaflet DA-M, 29 the footnote. Part B: 30 to 60, with the sheet at 59 and the one form at 60.
- Not captured: the agreement of 26 February 2010 and the protocol of 2019 that amends it; the mutual agreements that Part B lists; the Dutch form IB 92 Universeel and the form R-NL 1 (810) that the sheet names; the leaflet DA-M, which is a source of its own in this wiki; versions in other languages, which were not looked for.
- Language: the text is German, with Dutch names of a tax and a form, and three entries of Part B are English. It is left as it is. Nothing here is translated.

Everything below this line is the text as published, unedited apart from what is listed above.

---

# Part A. The sheet "Niederlande", status 1 January 2022

[1] Eidgenössisches Finanzdepartement EFD
Staatssekretariat für internationale Finanzfragen SIF
Sektion Bilaterale Steuerfragen und Doppelbesteuerung

[2] NIEDERLANDE{1}

[3] Stand 1. Januar 2022

[4] Inhalt

[5] Übersicht über die Auswirkungen des Abkommens | 1

[6] Anrechnung ausländischer Quellensteuern (vgl. Bemerkung Ziff. IV) | 2

[7] Formular R - NL 1 (810)

[8] Formular R - NL 1 (810) a

[9] Übersicht über die Auswirkungen des Abkommens

## I. Ausmass der Entlastungen

[10] Art der Einkünfte | niederländische Steuer: Bezeichnung | Satz % | Entlastung durch Abkommen: um % | auf % | Verfahren | Bemerkungen unter Ziff.

[11] Dividenden an |  |  |  |  |  | 

[12] − Gesellschaft mit Beteiligung ab 10 % | Dividendbelasting | 15 | 15 | 0 | Entlastung / Erstattung | 

[13] − Vorsorgeeinrichtungen und Sozialversicherungen | Dividendbelasting | 15 | 15 | 0 | Entlastung / Erstattung | 

[14] − Übrige | Dividendbelasting | 15 | - | 15 |  | 

[15] Zinsen aus |  |  |  |  |  | 

[16] − Gewinnobligationen | Dividendbelasting | 15 | - | 15 | Entlastung / Erstattung | II 1

[17] − anderen Forderungen | - | - | - | 0 | - | II 1

[18] Lizenzgebühren | - | - | - | 0 | - | 

[19] Pensionen und Renten | Einkommenssteuer | 15 |  | 15 |  | II 2

## II. Besonderheiten

[20] 1. Zinsen unterliegen in den Niederlanden keiner Quellensteuer. Zinsen aus gewissen hybriden Anleihen werden jedoch nach innerstaatlichem Recht und damit unter dem Abkommen wie Dividenden behandelt (vgl. Ziff. XI des Protokolls zum Abkommen).

[21] 2. Pensionen und Sozialversicherungsrenten an ausserhalb der Niederlande domizilierte Personen werden in den Niederlanden nach dem progressiven Einkommensteuertarif besteuert. Ab dem 1. Januar 2021 sind Pensionen und Renten der Sozialversicherung einer Besteuerung in den Niederlanden unterstellt, aber die Steuer darf bei wiederkehrenden Leistungen 15 % des Bruttobetrags der Zahlung nicht übersteigen. In der Schweiz werden 2/3 des Nettobetrags der Pension ebenfalls besteuert.

## III. Verfahren

### 1. Entlastung:

[22] Eine Entlastung von der niederländischen Quellensteuer auf Dividenden von 15 % kann unabhängig von der Beteiligungshöhe bis auf die vom Abkommen vorgesehene Sockelsteuer beantragt werden.

[23] a. Für Beteiligungen unter 10 % kann das Formular IB 92 Universeel (abrufbar auf der Internetpräsenz der niederländischen Steuerbehörden www.belastingdienst.nl) verwendet werden.

[24] b. Schweizerische Gesellschaften mit Beteiligungen an niederländischen Gesellschaften von mehr als 10 % des Kapitals gemäss Art. 10 Abs. 3 des Abkommens bzw. von mehr als 25 % gemäss § 15 des Zinsbesteuerungsabkommens sind gehalten, die ausschüttende niederländische Gesellschaft zu kontaktieren, welche bei den zuständigen Behörden um die Entlastung an der Quelle ersucht.

### 2. Erstattung:

[25] Die Erstattung der bereits an der Quelle erhobenen niederländischen Quellensteuer auf Dividenden von 15 % kann nachträglich im vom Abkommen vorgesehenen Umfang zurückerstattet werden. Die Frist für die Beantragung der Rückerstattung beträgt fünf Jahre. Der Antrag ist wie folgt zu stellen:

[26] a. Für Beteiligungen unter 10 % kann das Formular IB 92 Universeel (abrufbar auf der Internetpräsenz der niederländischen Steuerbehörden www.belastingdienst.nl) verwendet werden. Ebenfalls gebräuchlich ist das unter dem vormaligen Abkommen mit den Niederlanden verwendete Formular R-NL 1 (810).

[27] b. Schweizerische Gesellschaften mit Beteiligungen an niederländischen Gesellschaften von mehr als 10 % des Kapitals gemäss Art. 10 Abs. 3 des Abkommens bzw. von mehr als 25 % gemäss § 15 des Zinsbesteuerungsabkommens beantragen die Rückerstattung der niederländischen Quellensteuer auf Dividenden mit dem unter dem vormaligen Abkommen mit den Niederlanden verwendeten Formular R-NL 1 (810) oder durch formlose Kontaktaufnahme mit der ausschüttenden niederländischen Gesellschaft.

## IV. Besondere Entlastungen von den schweizerischen Steuern

[28] Vgl. Ausführungen zur Anrechnung ausländischer Quellensteuern (Merkblatt DA-M). https://www.estv.admin.ch/estv/de/home/verrechnungssteuer/fachinformationen/merkblaetter.html

[29] Fussnote 1: Die Daten und Informationen in diesem Dokument dienen ausschliesslich informativen Zwecken, ohne jegliche Garantie seitens der Schweizerischen Eidgenossenschaft für deren Richtigkeit. Dieses Dokument wird periodisch aktualisiert, verbindlich bleiben jedoch einzig die gesetzlichen Bestimmungen, namentlich jene der Doppelbesteuerungsabkommen. Insbesondere in Bezug auf Informationen über das interne Recht des Partnerstaats (beispielsweise Quellensteuertarife und Fristen für die Rückerstattung etc.) sind die Steuerpflichtigen gehalten, die Informationen direkt mit den zuständigen Behörden des Partnerstaats zu prüfen.

---

# Part B. The tax administration's page for the Netherlands ("Niederlande")

[30] Hier finden Sie das von der Schweiz mit den Niederlanden abgeschlossene Doppelbesteuerungsabkommen sowie weitere staatenbezogene Veröffentlichungen.

## I. Abkommen des Bundes

### 1. Abkommen von 2010 betr. Einkommenssteuern

[31] SR 0.672.963.61 / AS 2011 4967 Abkommen zwischen der Schweizerischen Eidgenossenschaft und dem Königreich der Niederlande zur Vermeidung der Doppelbesteuerung auf dem Gebiet der Steuern vom Einkommen (mit Prot. und Verständigungsvereinbarung) vom 26. Februar 2010

[32] In Kraft getreten: 9. November 2011

### 2. Änderungprotokoll von 2019

[33] AS 2020 4839 Protokoll zwischen der Schweizerischen Eidgenossenschaft und dem Königreich der Niederlande zur Änderung des Abkommens vom 26. Februar 2010 zwischen der Schweizerischen Eidgenossenschaft und dem Königreich der Niederlande zur Vermeidung der Doppelbesteuerung auf dem Gebiet der Steuern vom Einkommen vom 12. Juni 2019

[34] In Kraft getreten: 30. November 2020

### 3. a. Abkommen von 1951 (ersetzt durch Abkommen vom 26. Februar 2010)

[35] AS 1952 179 Abkommen zwischen der Schweizerischen Eidgenossenschaft und dem Königreich der Niederlande zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen vom 12. November 1951

[36] AS 1952 192 Zusatzprotokoll zu dem am 12. November 1951 im Haag unterzeichneten Abkommen zwischen der Schweizerischen Eidgenossenschaft und dem Königreich der Niederlande zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen vom 12. November 1951

### 3. b. Abkommensänderung von 1966

[37] AS 1966 1630 Abkommen zur Aenderung und Ergänzung des am 12. November 1951 im Haag unterzeichneten Abkommens zwischen der Schweizerischen Eidgenossenschaft und dem Königreich der Niederlande zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen vom 22. Juni 1966

### 4. Erbschaftssteuerabkommen von 1951

[38] SR 0.672.963.62 / AS 1952 194 Abkommen zwischen der Schweizerischen Eidgenossenschaft und dem Königreich der Niederlande zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Erbschaftssteuern vom 12. November 1951

## II. Botschaft und Genehmigungsbeschluss

### 1. Änderungsprotokoll von 2019

[39] BBl 2019 7975 Botschaft zur Genehmigung eines Protokolls zur Änderung des Doppelbesteuerungsabkommens zwischen der Schweiz und den Niederlanden vom 6. November 2019

[40] AS 2020 4837 Bundesbeschluss über die Genehmigung eines Protokolls zur Änderung des Doppelbesteuerungsabkommens zwischen der Schweiz und den Niederlanden vom 19. Juni 2020

[41] In Kraft getreten durch Notifikation: 30. November 2020

### 2. Abkommen 2010

[42] BBl 2010 5787 Botschaft zur Genehmigung eines Doppelbesteuerungsabkommens zwischen der Schweiz und den Niederlanden vom 25. August 2010

[43] AS 2011 4965 Bundesbeschluss über die Genehmigung eines Doppelbesteuerungsabkommens zwischen der Schweiz und den Niederlanden vom 17. Juni 2011

[44] Notenaustausch: 9. November 2011

### 3. a. Abkommensänderung von 1966

[45] BBl 1966 I 1326 Botschaft des Bundesrates an die Bundesversammlung über die Genehmigung des Abkommens zur Änderung und Ergänzung des Abkommens zwischen der Schweiz und den Niederlanden zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen vom 8. Juli 1966

[46] AS 1966 1629 Bundesbeschluss (Genehmigung) vom 7. Dezember 1966

[47] Austausch der Ratifikationsurkunden: 22. Dezember 1966

### 3.b. Abkommen und Zusatzprotokoll von 1951

[48] BBl 1951 III 804 Botschaft des Bundesrates an die Bundesversammlung über die Genehmigung der zwischen der Schweiz und dem Königreich der Niederlande zur Vermeidung der Doppelbesteuerung vereinbarten Abkommen vom 20. November 1951

[49] AS 1952 177 Bundesbeschluss (Genehmigung beider Abkommen) vom 18. Dezember 1951

[50] Austausch der Ratifikationsurkunden: 9. Januar 1952

## III. Verständigungsvereinbarungen

### 1. Verständigungsvereinbarung vom 6. und 29. September 2022

[51] Mutual agreement on the implementation of the arbitration process pursuant to paragraph 5 of Article 25 PDF 406.64 kB 23. Oktober 2023

### 2. Verständigungsvereinbarung vom 12. resp. 21. März 2018

[52] Competent Authority Agreement with respect to a Netherland fiscal investments institutions by a Swiss contractual found (found commun de placement „FCP”) and a Swiss open endet investment fund (société d’investissement à capital variable “SICAV) PDF 120.84 kB 23. Oktober 2023

### 3. Verständigungsvereinbarung vom 14. März 2016

[53] Competent Authority Agreement with respect to a Netherland Closed found for a mutual account and Swiss limited partnerships for collective capital investment PDF 74.09 kB 23. Oktober 2023

### 4. Verständigungsvereinbarung vom 31. Oktober 2011

[54] AS 2012 4079 Verständigungsvereinbarung über die Auslegung von Paragraph XVI Buchstabe b des Protokolls zum Abkommen vom 26. Februar 2010 zwischen der Schweizerischen Eidgenossenschaft und dem Königreich der Niederlande zur Vermeidung der Doppelbesteuerung auf dem Gebiet der Steuern vom Einkommen vom 31. Oktober 2011

## IV. Ausführungsvorschriften und Kreisschreiben

[55] AS 1952 325 Bundesratsbeschluss über die Ausführung des Abkommens zwischen der Schweizerischen Eidgenossenschaft und dem Königreich der Niederlande zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen (Rückerstattung der Quellensteuern von Kapitalerträgen) vom 28. März 1952

[56] AS 1967 729 Bundesratsbeschluss betreffend die Aenderung des Bundesratsbeschlusses über die Ausführung des Doppelbesteuerungsabkommens mit den Niederlanden vom 11. April 1967

[57] AS 1952 I 660 Kreisschreiben des Bundesrates *) betreffend die Doppelbesteuerungsabkommen mit den Niederlanden vom 28. März 1952

[58] *) weitgehend überholt

## V. Übersicht über die Auswirkungen des Abkommens

[59] Niederlande PDF 336.57 kB 19. September 2022

## VI. Formulare

### Antrag auf Rückerstattung der schweizerischen Verrechnungssteuer für Berechtigte mit Wohnsitz im Ausland

[60] 81 - Niederlanden QDF 129.42 kB 7. September 2026
