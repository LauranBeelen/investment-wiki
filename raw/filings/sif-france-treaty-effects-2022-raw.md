# Raw capture: "Frankreich", federal sheet on the effects of the double taxation agreement with France, status 1 January 2022, with the Federal Tax Administration's web page for France

- Part A, the sheet: "FRANKREICH", "Stand 1. Januar 2022", by the State Secretariat for International Finance (Staatssekretariat für internationale Finanzfragen SIF, Sektion Bilaterale Steuerfragen und Doppelbesteuerung) in the Federal Department of Finance, in German, 5 pages as a PDF. File: https://www.estv.admin.ch/dam/de/sd-web/peZXgR-r2SqC/int-laender-frankreich-de.pdf (Drive file id 1s06i2ueynykJOm_aEUk-SExXpht3CY9p, 377,284 bytes, sha256 6a9b58810ec82675171a73e519d81374d960bbd62271f4eea96ad17e289c68e5). The PDF's own properties give the title "Steuerentlastungen auf Grund von Doppelbesteuerungsabkomen - Frankreich", the author "Staatssekretariat für internationale Finanzfragen SIF" and a creation date of 6 January 2022.
- Part B, the page that lists it: https://www.estv.admin.ch/de/frankreich (464,012 bytes, sha256 80527ffa466f957bfeb5257c7512fe9d2aae7374ad91f41aa4f14d1fcfde5d11; the page says "Aktualisiert am 27. Nov. 2026"). It lists the sheet under "V. Übersicht über die Auswirkungen des Abkommens" as "Frankreich" with the date 19 September 2022 (paragraph 141).
- Retrieved: 2026-12-10, both parts.
- Method, Part A: the characters of the PDF were taken with their positions (the Python library pdfplumber) and put into lines and numbered paragraphs by a script, as for the sheet on the United Kingdom. A space stands only where the file itself has a space character. Lines at the normal line spacing are one paragraph; a larger space starts a new one, and so does a new page. A word divided at the end of a line is joined again (42 times, which is every line that ends with a hyphen).
- Headings: the headings with Roman numbers are given as headings of the second level, "Steuergutschrift" and those with capital letters as the third, those with a number as the fourth and those with a small letter as the fifth. Headings carry no paragraph number. The line "Übersicht über die Auswirkungen des Abkommens", which is printed as a title above section I, is paragraph 12. Paragraph 32 is printed in bold and underlined as a title of four lines; it is given a number here. The items "a)" and "b)" in paragraphs 51 and 52 keep their letter at the start of the paragraph.
- The contents (page 1, paragraphs 4 to 11): each entry is one paragraph, with the page number the print gives after an upright stroke. The entries are not the headings of the sheet word for word: the sheet has no heading "Formulare 5000 – 5003" or "Pauschale Steueranrechnung", and its number 6 is headed "Verschiedenes". The heading "Fristen" stands on page 5 of the file, and the contents give page 4.
- The table (pages 1 and 2, paragraphs 13 to 31) has seven columns: kind of income; French tax, its name; rate in percent; relief by the agreement from, in percent; to, in percent; forms; remarks, see number. Each row is one numbered paragraph with the cells between upright strokes; a cell that is empty in the print is empty here. The heading is printed in two lines: "Französische Steuer" stands above "Bezeichnung" and "Satz %", "Entlastung durch Abkommen" above the three columns from "von %" to "Formulare", and "Bemerkungen" above "Siehe Ziff"; here each of the three is put before the first column it stands above, with a colon. The print repeats the heading at the top of page 2 (paragraph 29). The rows without figures are headings of the rows under them; "Natürliche Personen" and "Juristische Personen" are printed in italics and underlined. The decimal sign is as printed: a comma in "12,8", "33,33" and "28,33" and a point in "26.5" and "11.5".
- Signs: the dash before "Regel", "Beteiligungen ab 10 %", "für Dividenden und Zinsen" and "für Lizenzgebühren" and the dot before the rows with dates are characters of a symbol font in the file (5 dashes and 8 dots). They are given here as "−" and "•". In paragraph 36 the letters "ter" of "119ter" are printed raised; here they stand on the line.
- The footnotes: the title carries a footnote call, shown here as {1}, and the figure "12,8" in the column "auf %" of paragraph 16 carries one, shown as {2}. The footnotes stand at the foot of page 1, the first in a frame and in italics, and here as paragraphs 65 and 66, the last of Part A, beginning "Fussnote 1:" and "Fussnote 2:".
- Addresses: the letterhead in paragraph 1 and the two postal addresses in paragraphs 58 and 60 keep the print's line breaks.
- Check, Part A: the letters and the digits of the capture, counted character by character, are the same as those of the PDF's characters less what is listed as dropped (12,056 letters and digits, 100 of them dropped), leaving aside the numbers in square brackets and the word "Fussnote" added here. The running text of pages 2 to 5 (paragraphs 32 to 64) is also in the same order as the lines of the PDF. A second extraction, by `pdftotext` without options, has the same letters and digits, counted character by character. The table was compared by eye with images of pages 1 and 2.
- Dropped, Part A: at the foot of page 1 the office's name and "www.sif.admin.ch"; on every page the file mark "047 \ COO", and on pages 2 to 5 the page numbers "2/5" to "5/5". The federal logo is an image and is not captured. Bold and italic type, the wide spacing of the title's letters and underlining are not kept; the print sets in bold the words from "Rückerstattungsanträge" to "Verfahren" in the last sentence of paragraph 45, the opening words of paragraphs 53 and 54, and the first lines of the two addresses.
- Left as printed: "Buchstage" and "in andrer Weise" in paragraph 34; "Entlastungsanspruche" in paragraph 35; "(www.impots.gouv.fr;)" in paragraph 38; "B.O.I. 4 J-1-05" in paragraph 42 beside "B.O.I. 4 JH-1-05" in paragraph 45; "Dividendenzahlenden Gesellschaften" in paragraph 44; "bei im Falle von natürlichen Personen" in paragraph 61; "10 rue de Centre-TSA" in both addresses; the two strokes in the web address in paragraph 64; "Artikel 11 Absatz 1 Buchstabe b) ii)" in the title that is paragraph 32 beside "Artikel 11 Absatz 2 Buchstabe b) ii)" in paragraphs 34 and 36. The web addresses were not opened.
- Method, Part B: the page was downloaded and the text of its main part taken, one numbered paragraph for each paragraph or list item, with the page's own headings kept. Links, navigation, the page's own table of contents and the contact block at its end are dropped, and so are two lines that read "Formular als Drucksache bestellen" and one that reads "Snapform Viewer". The page's heading itself, "Frankreich", is not given a number. The page numbers two of its headings "1.a." and has none numbered "1.b."; that is left as it is. In many entries the first words are the label of a link, often a number in the compilation of federal law, and the description follows. An entry for a file ends with the file's type, size and date as the page shows them.
- Reading aid: the numbers in square brackets were added at capture and are not in the originals. Part A: 1 to 3 the letterhead, title and status, 4 to 11 the contents, 12 the title of the overview, 13 to 31 the table of section I (dividends 14 to 27, interest 28, licence fees 30, pensions 31), 32 to 36 section II, 37 to 64 section III on the procedure (general 37 to 41, the simplified procedure for dividends 42 to 45, the ordinary procedure 46 to 50, the forms 51 to 54, where to send them 55 to 60, time limits 61 and 62, vouchers 63, a pointer to the leaflet DA-M 64), 65 and 66 the footnotes. Part B: 67 to 148, with the sheet at 141 and the forms at 142 to 148.
- Not captured: the agreement of 9 September 1966 and its additional agreements; the mutual agreements and the cantons' agreements that Part B lists; the French forms 5000 to 5003 and their notes, which Part B lists by name; the French directives the sheet names; the leaflet DA-M, which is a source of its own in this wiki; versions in other languages, which were not looked for.
- Language: the text is German, with French names of offices, forms and documents, and some entries of Part B are French. It is left as it is. Nothing here is translated.

Everything below this line is the text as published, unedited apart from what is listed above.

---

# Part A. The sheet "Frankreich", status 1 January 2022

[1] Eidgenössisches Finanzdepartement EFD
Staatssekretariat für internationale Finanzfragen SIF
Sektion Bilaterale Steuerfragen und Doppelbesteuerung

[2] FRANKREICH{1}

[3] Stand 1. Januar 2022

[4] Inhalt

[5] Übersicht über die Auswirkungen des Abkommens | 1

[6] Ausmass der Entlastungen | 1

[7] Verfahren bezüglich der Steuerentlastungen für Einkünfte aus französischen Quellen | 2

[8] Formulare 5000 – 5003 | 4

[9] Fristen | 4

[10] Belege | 5

[11] Pauschale Steueranrechnung (siehe Ziff. 6 hiernach) | 5

[12] Übersicht über die Auswirkungen des Abkommens

## I. Ausmass der Entlastungen

[13] Art der Einkünfte | Französische Steuer: Bezeichnung | Satz % | Entlastung durch Abkommen: von % | auf % | Formulare | Bemerkungen: Siehe Ziff

[14] Dividenden | Steuerrückbehalt |  |  |  |  | II

[15] Natürliche Personen |  |  |  |  |  | 

[16] − Regel |  | 12,8 | 0 | 12,8{2} | 5001 | III B

[17] Juristische Personen |  |  |  |  |  | 

[18] − Regel |  |  |  |  |  | 

[19] • bis 31.12.2019 |  | 30 | 15 | 15 | 5001 | III B

[20] • vom 1.1 bis 31.12.2020 |  | 28 | 13 | 15 | 5001 | III B

[21] • vom 1.1 bis 31.12.2021 |  | 26.5 | 11.5 | 15 | 5001 | III B

[22] • ab 1.1.2022 |  | 25 | 10 | 15 | 5001 | III B

[23] − Beteiligungen ab 10 % |  |  |  |  |  | 

[24] • bis 31.12.2019 |  | 30 | 30 | 0 | 5001 | III B

[25] • vom 1.1 bis 31.12.2020 |  | 28 | 28 | 0 | 5001 | III B

[26] • vom 1.1 bis 31.12.2021 |  | 26.5 | 26.5 | 0 | 5001 | III B

[27] • ab 1.1.2022 |  | 25 | 25 | 0 | 5001 | III B

[28] Zinsen |  | 0 | 0 | 0 | 5002 | 

[29] Art der Einkünfte | Französische Steuer: Bezeichnung | Satz % | Entlastung durch Abkommen: von % | auf % | Formulare | Bemerkungen: Siehe Ziff

[30] Lizenzgebühren |  | 33,33 | 28,33 | 5 | 5003 | III B

[31] Pensionen und Renten |  | 0/12/20 | voll | 0 |  | 

## II. Besonderheiten

### Steuergutschrift

[32] Artikel 15, Absatz 1 Zinsbesteuerungsabkommen – Verhältnis zwischen Artikel 11 Absatz 1 Buchstabe b) ii) des Doppelbesteuerungsabkommens Schweiz-Frankreich von 1966 und Artikel 15 Absatz 1 des Zinsbesteuerungsabkommens zwischen der Schweiz und der Europäischen Gemeinschaft

[33] Im Rahmen der Verständigungsvereinbarung vom 23. November 2006 haben sich die zuständigen Behörden beider Vertragsstaaten zur Frage der Besteuerung von aus französischen Quellen stammenden Dividenden geeinigt. Diese gilt für Dividendenausschüttungen mit Fälligkeit ab 1. Juli 2005.

[34] Laut Artikel 11 Absatz 2 Buchstage b) i) können Dividenden, die eine in einem Vertragsstaat ansässige Gesellschaft einer im anderen Vertragsstaat ansässigen Gesellschaft zahlt, der die Nutzungsberechtigung an diesen Dividenden zusteht und die direkt oder indirekt über eine Beteiligung von mindestens 10 % an der anderen Gesellschaft verfügt, nur in diesem anderen Staat besteuert werden. Diese Regelung kommt nach Artikel 11 Absatz 2 Buchstabe b) ii) indessen dann nicht zum Tragen, wenn die Nutzungsberechtigte eine in einem Vertragsstaat ansässige Gesellschaft ist, an der eine oder mehrere nicht in diesem Staat oder in einem Mitgliedstaat der Europäischen Union ansässige Personen überwiegend, unmittelbar oder mittelbar, durch Beteiligung oder in andrer Weise interessiert sind, und wenn weder die die Dividenden zahlende noch die sie beziehende Gesellschaft an der Börse kotiert sind.

[35] Frankreich wendet diese Bestimmungen auch auf Entlastungsanspruche im Sinne von Artikel 15 Absatz 1 des Abkommens zwischen der Schweiz und der Europäischen Gemeinschaft über Regelungen, die den in der Richtlinie 2003/48/EG des Rates im Bereich der Besteuerung von Zinserträgen festgelegten Regelungen gleichwertig sind (nachfolgend „Zinsbesteuerungsabkommen“), an.

[36] Die Bestimmungen von Artikel 11 Absatz 2 Buchstabe b) ii) gelten beim Vorliegen einer 25 % übersteigenden Beteiligung dann nicht, wenn die an den Dividenden nutzungsberechtigte Gesellschaft einerseits der in Artikel 119ter 3 des Code général des impôts enthaltenen Verpflichtung nachkommt und dartut, dass die Beteiligungsverhältnisse nicht hauptsächlich die Befreiung von einer Besteuerung an der Quelle bezwecken und dass anderseits die Schweiz den zuständigen französischen Behörden in solchen Fällen bei Bedarf Amtshilfe gewährt.

## III. Verfahren bezüglich der Steuerentlastungen für Einkünfte aus französischen Quellen

### A. Allgemeines

[37] Seit dem 1. Januar 2007 stellen die französischen Behörden neue Formulare hinsichtlich der Entlastung von der französischen Quellensteuer auf Grund der von Frankreich mit anderen Staaten abgeschlossenen Doppelbesteuerungsabkommen zur Verfügung.

[38] Diese Formulare umfassen das Formular 5000 (Wohnsitzbescheinigung), welches, je nach Art der Einkünfte, durch das Formular 5001 (Dividenden), 5002 (Zinsen) oder 5003 (Lizenzgebühren) zu ergänzen ist. Die Formulare stehen in elektronischer Form auf der Internetseite des „Ministère français de l’Economie et des Finances“ (www.impots.gouv.fr;) zur Verfügung. Entsprechende Erläuterungen zu den Formularen sind ebenfalls verfügbar.

[39] Die Formulare bestehen jeweils aus drei Ausfertigungen mit identischem Inhalt. Das für die französischen Behörden bestimmte Exemplar ist in französischer Sprache abgefasst, für die beiden weiteren Exemplare (welche für den Ertragsgläubiger selbst sowie die für ihn zuständige Steuerbehörde - in der Schweiz der Kanton - bestimmt sind) hat der Ertragsgläubiger die Möglichkeit, die für ihn passende Sprache auszuwählen (deutsch, französisch, italienisch, englisch, spanisch oder niederländisch).

[40] Die Formulare können direkt am Bildschirm ausgefüllt und im Anschluss ausgedruckt werden. In der Folge sind die Formulare der zuständigen Steuerbehörde des Ansässigkeitsstaates zur Bestätigung (in der Schweiz dem Kanton) vorzulegen, bevor die Anträge an die zuständige Stelle in Frankreich weitergeleitet werden.

[41] Auf Grund des universellen Charakters der Formulare, sind diese nicht speziell auf das Verhältnis Frankreichs mit der Schweiz angepasst worden. In diesem Zusammenhang wird auf die nachfolgenden Erläuterungen verwiesen.

### B. Verfahren

#### 1. Im Allgemeinen

##### a. Vereinfachtes Verfahren („procédure simplifiée“) bezüglich Dividenden

[42] Mit der französischen Verwaltungsdirektive vom 25. Februar 2005 (vgl. B.O.I. 4 J-1-05) wurde ein vereinfachtes Verfahren zur Gewährung der im Abkommen festgelegten Quellensteuersätze bezüglich Dividenden eingeführt. Dieses Verfahren, welches grundsätzlich allen Personen offen steht, welche in einem Staat ansässig sind, der mit Frankreich ein Doppelbesteuerungsabkommen abgeschlossen hat, erlaubt den französischen Zahlstellen die direkte Anwendung des abkommensrechtlich festgelegten Quellensteuersatzes unter der Voraussetzung, dass der Ertragsgläubiger eine Wohnsitzbescheinigung seines Ansässigkeitsstaates beibringt. Um in den Genuss dieses vereinfachten Verfahrens zu gelangen genügt es, ein bestätigtes Formular 5000 vor der Fälligkeit der Dividende einzureichen, ohne dabei das Formular 5001 beilegen zu müssen.

[43] Im Falle der Schweiz wird das vereinfachte Verfahren ab dem 1. September 2010 sowohl auf natürliche Personen als auch auf juristische Personen und schweizerische Anlagefonds angewendet (vgl. Weisung Frankreichs vom 24. August 2010, eingefügt im Bulletin Officiel des Finances Publiques – Impôts, identifiant juridique; BOI-INT-CVB-CHE-10-20-30).

[44] Bezüglich der Ausstellung von Wohnsitzbescheinigungen an natürliche Personen zum Zwecke der Beanspruchung des vereinfachten Verfahrens sind die Steuerpflichtigen gebeten, den kantonalen Steuerbehörden Angaben über die Anzahl der gehaltenen Titel sowie die Namen der Dividendenzahlenden Gesellschaften zu machen.

[45] Um in den Genuss dieses vereinfachten Entlastungsverfahrens an der Quelle zu gelangen, muss für schweizerische Anlagefonds das Formular für die Wohnsitzbestätigung und der Fragebogen unter Beilage I resp. II der Weisung vom 25. Februar 2005 (vgl. B.O.I. 4 JH-1-05) verwendet werden. Die ausgefüllten Anträge müssen zur Bestätigung an die Eidg. Steuerverwaltung geschickt werden, welche sie dem Gläubiger zurücksendet. Dieser lässt sie der betreffenden französischen Zahlstelle zukommen. Für Rückerstattungsanträge für Dividenden, Zinsen und Lizenzgebühren bleibt das bisherige Verfahren weiterhin anwendbar.

##### b. Ordentliches Entlastungsverfahren bezüglich Dividenden, Zinsen und Lizenzgebühren

[46] Die Steuerpflichtigen, welche die Entlastung von der französischen Quellensteuer auf Dividenden nicht im Rahmen des vereinfachten Verfahrens geltend machen konnten sowie diejenigen Steuerpflichtigen, welche die Anwendung der Abkommensbestimmungen bezüglich Zinsen und Lizenzgebühren beanspruchen, müssen entweder das Formular 5001, 5002 oder 5003 (entsprechend der Art der Einkünfte) zusammen mit der Wohnsitzbescheinigung auf Formular 5000 ausfüllen. Für die Geltendmachung stehen dem Gläubiger grundsätzlich zwei Möglichkeiten offen:

[47] Direkte Entlastung an der Quelle:

[48] Sofern die entsprechenden Formulare dem Schuldner oder der beauftragten französischen Zahlstelle vor Fälligkeit der Erträge beigebracht werden können, ist der Schuldner oder die Zahlstelle berechtigt, den Ertrag unter Abzug der im Abkommen vorgesehenen Steuer auszuzahlen.

[49] Rückerstattung der Steuer:

[50] Hat der Ertragsgläubiger die Formulare nicht vor der Fälligkeit der Erträge beim Schuldner oder der zuständigen Zahlstelle eingereicht, nimmt der Schuldner oder die Zahlstelle die Auszahlung unter Abzug der vollen Steuer nach internem Recht Frankreichs vor. Der Ertragsgläubiger hat in der Folge die Möglichkeit, die Rückerstattung der nach dem Abkommen zuviel erhobenen Steuer zu beantragen.

#### 2. Formulare

[51] a) Die Wohnsitzbescheinigung (5000) ist für ein Kalenderjahr gültig. Im Falle einer Mehrzahl von Schuldnern oder Zahlstellen ist die Wohnsitzbescheinigung jedem Schuldner oder jeder Zahlstelle einzureichen. In diesem Fall ist es ausreichend, eine Kopie der beglaubigten Wohnsitzbescheinigung, welche zuvor an einen anderen Schuldner oder eine andere Zahlstelle geschickt worden ist, einzureichen. Im Falle der Geltendmachung einer direkten Entlastung von der französischen Steuer auf Dividenden, Zinsen und Lizenzgebühren, sind die Formulare 5001, 5002 oder 5003 vor jeder Ertragsfälligkeit neu auszustellen.

[52] b) Die Bestimmungen von Artikel 9 des Abkommens zwischen der Schweiz und der Europäischen Union über den automatischen Informationsaustausch über Finanzkonten sind im Verhältnis zu Frankreich ebenfalls direkt anwendbar. Die Formulare 5001, 5002 und 5003 beziehen sich in diesem Zusammenhang lediglich auf die Richtlinien: 90/435/EWG (gegenwärtig 2011/96/EU, durch Richtlinie 2014/86/EU geändert) sowie 2003/49/EG.

[53] Bei Formular 5001 genügt es, das erste Kästchen unter Punkt I anzukreuzen, da die in der Schweiz ansässigen Personen, welche die entsprechenden Voraussetzungen erfüllen, grundsätzlich einen Anspruch auf die gleichen Vorteile hinsichtlich Dividenden haben, wie die in einem Mitgliedstaat der EU ansässigen Personen.

[54] Im Falle der Formulare 5002 und 5003 genügt es, das Kästchen unter Punkt III respektive Punkt IV anzukreuzen, da die in der Schweiz ansässigen Personen, welche die entsprechenden Voraussetzungen erfüllen, einen Anspruch auf die gleichen Vorteile hinsichtlich Zinsen und Lizenzgebühren haben, wie die in einem Mitgliedstaat der EU ansässigen Personen.

#### 3. Einreichung und Weiterleitung der Formulare

[55] Sämtliche Anträge sind bei der für den Ertragsgläubiger zuständigen kantonalen Steuerbehörde einzureichen, welche die erforderliche Bestätigung anbringt und dem Gläubiger die für die französische Behörde sowie die für ihn bestimmte Antragsausfertigung zurücksendet.

[56] Es obliegt in der Folge dem Gläubiger, den Antrag an die entsprechende Adresse der französischen Zahlstelle weiterzuleiten. Sofern die Reduktion an der Quelle nicht möglich war oder wenn der den Steuersatz übersteigende Betrag der Steuern von der Zahlstelle nicht angerechnet werden konnte, ist der Rückerstattungsantrag an die folgende Adresse zu richten:

[57] − für Dividenden und Zinsen

[58] Direction des Résidents à l’Etranger et des Services Généraux
Pôle revenus de capitaux mobiliers
10 rue de Centre-TSA 30012
F-93 165 Noisy-le-Grand CEDEX

[59] − für Lizenzgebühren

[60] Direction des Résidents à l’Etranger et des Services Généraux
10 rue de Centre-TSA
F-93 160 Noisy-le-Grand

#### 4. Fristen

[61] Anträge für Dividenden, Zinsen und Lizenzgebühren können eingereicht werden, sobald der Betrag der Einkünfte bekannt ist (Ausnahme: vereinfachtes Verfahren bezüglich Dividenden bei im Falle von natürlichen Personen).

[62] Anträge auf Rückerstattung der französischen Steuer müssen der zuständigen französischen Behörde spätestens am 31. Dezember des zweiten Jahres zugehen, das auf das Inkasso der Erträge folgt, da der Anspruch auf Rückerstattung ansonsten verwirkt. Es ist deshalb zu berücksichtigen, dass die Anträge so frühzeitig ausgestellt werden, dass sie nach der Bestätigung durch die kantonale Steuerbehörde noch rechtzeitig an die zuständige Behörde in Frankreich weitergeleitet werden können.

#### 5. Belege

[63] Anträgen auf Rückerstattung der von Dividenden, Zinsen und Lizenzgebühren abgezogenen Quellensteuer sind je nachdem Formular 5001, 5002 oder 5003 beizulegen. Dem Antrag ist das Original einer Steuerbescheinigung der auszahlenden Stelle beizufügen, die die französische Quellensteuer einbehalten hat. Die Bescheinigung muss die Beträge und Daten der Zahlungen an die französische Steuerverwaltung enthalten sowie die Bestätigung, dass die auszahlende Stelle selbst die französische Steuer nicht erstattet hat.

#### 6. Verschiedenes

[64] Im Weiteren vgl. Ausführungen zur Anrechnung ausländischer Quellensteuern (Merkblatt DA-M) https://www.estv.admin.ch/estv/de/home/verrechnungssteuer//fachinformationen/merkblaetter.html

[65] Fussnote 1: Die Daten und Informationen in diesem Dokument dienen ausschliesslich informativen Zwecken, ohne jegliche Garantie seitens der Schweizerischen Eidgenossenschaft für deren Richtigkeit. Dieses Dokument wird periodisch aktualisiert, verbindlich bleiben jedoch einzig die gesetzlichen Bestimmungen, namentlich jene der Doppelbesteuerungsabkommen. Insbesondere in Bezug auf Informationen über das interne Recht des Partnerstaats (beispielsweise Quellensteuertarife und Fristen für die Rückerstattung etc.) sind die Steuerpflichtigen gehalten, die Informationen direkt mit den zuständigen Behörden des Partnerstaats zu prüfen.

[66] Fussnote 2: Um eine Dividende mit einem Rückbehalt von 12,8% zu erhalten, kann der Gläubiger das vereinfachte Verfahren anwenden (vgl. Ziff. III B 1. a. hiernach). Wird die Dividende mit einem höheren Rückbehalt ausbezahlt, kann die Rückerstattung der Differenz zwischen 12,8% und dem höheren zurückbehaltenen Betrag in Frankreich mittels ordentlichem Verfahren beantragt werden (vgl. Ziff. III B 1 b. hiernach).

---

# Part B. The tax administration's page for France ("Frankreich")

[67] Hier finden Sie das von der Schweiz mit Frankreich abgeschlossene Doppelbesteuerungsabkommen sowie weitere staatenbezogene Veröffentlichungen.

## I. Abkommen des Bundes

### 1.a. Abkommen auf dem Gebiet der Einkommens- und Vermögenssteuern und Zusatzprotokoll von 1966

[68] SR 0.672.934.91 / AS 1967 1079 Abkommen zwischen der Schweizerischen Eidgenossenschaft und der Französischen Republik zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen vom 9. September 1966

[69] SR 0.672.934.91 / AS 1967 1100 Zusatzprotokoll zum Abkommen zwischen der Schweizerischen Eidgenossenschaft und der Französischen Republik zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen vom 9. September 1966

[70] In Kraft getreten: 26. Juli 1967

### 1.a. Zusatzabkommen von 2023

[71] SR 0.672.934.91 / AS 2025 486 Zusatzabkommen zum geänderten Abkommen vom 9. September 1966 zwischen der Schweiz und Frankreich zur Vermeidung der Doppelbesteuerung auf dem Gebiet der Steuern vom Einkommen und vom Vermögen und zur Vermeidung von Steuerbetrug und Steuerflucht (zusammen ein Protokoll)

[72] Abgeschlossen am 27. Juni 2023 In Kraft getreten: 24. Juli 2025

### 1.c. Vereinbarung von 2014

[73] AS 2016 1195 Vereinbarung über die Änderung des Zusatzprotokolls zum revidierten Abkommen zwischen der Schweiz und Frankreich vom 9. September 1966 zur Vermeidung der Doppelbesteuerung auf dem Gebiet der Steuern vom Einkommen und vom Vermögen und zur Vermeidung von Steuerbetrug und Steuerflucht

[74] Abgeschlossen am 25. Juni 2014 In Kraft getreten durch Notenaustausch am 30. März 2016

### 1.d. Zusatzabkommen von 2009

[75] AS 2010 5683 Zusatzabkommen zum Abkommen zwischen der Schweiz und Frankreich zur Vermeidung der Doppelbesteuerung auf dem Gebiet der Steuern vom Einkommen und vom Vermögen und des zugehörigen Zusatzprotokolls), unterzeichnet am 9, September 1966 in Paris in der modifizierten Fassung der am 3. Dezember 1969 und am 22. Juli 1967 in Paris unterzeichneten Zusatzabkommen

[76] Unterzeichnet am 27. August 2009 In Kraft getreten: 4. November 2010

### 1.e. Zusatzabkommen von 1997

[77] SR 0.672.934.91 / AS 2000 1936 Zusatzabkommen vom 22. Juli 1997 zum Abkommen zwischen der Schweizerischen Eidgenossenschaft und der Französischen Republik zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen vom 9. September 1966 in der Fassung des Zusatzabkommens vom 3. Dezember 1969

[78] In Kraft getreten: 1. August 1998

### 1.f. Zusatzabkommen von 1969

[79] SR 0.672.934.91 / AS 1970 1300 Zusatzabkommen zum Abkommen zwischen der Schweiz und Frankreich zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen vom 3. Dezember 1969

[80] In Kraft getreten: 24. September 1970

### 2. Erbschaftssteuerabkommen von 1953

[81] AS 2014 3387 Abkommen zwischen der Schweizerischen Eidgenossenschaft und der Französischen Republik zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Erbschaftssteuern vom 31. Dezember 1953

[82] SR 0.672.934.92 / AS 1955 128 (per 31. Dezember 2014 gekündigt) Abkommen zwischen der Schweizerischen Eidgenossenschaft und der Französischen Republik zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Erbschaftssteuern vom 31. Dezember 1953

### 3. Abkommen betr. die Einkommens- und Vermögenssteuern von 1953 (ersetzt durch Abkommen von 1966)

[83] AS 1955 111 Abkommen zwischen der Schweizerischen Eidgenossenschaft und der Französischen Republik zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen vom 31. Dezember 1953

## II. Botschaft und Genehmigungsbeschluss

### 1. Abkommen auf dem Gebiet der Einkommens- und Vermögenssteuern

### a. Vereinbarung von 2023

[84] BBl 2023 2744 Botschaft zur Genehmigung und Umsetzung eines Zusatzabkommens zum Doppelbesteuerungsabkommen zwischen der Schweiz und Frankreich vom 22. November 2023

[85] AS 2025 504 Bundesbeschluss über die Genehmigung und die Umsetzung eines Zusatzabkommens zum Doppelbesteuerungsabkommen zwischen der Schweiz und Frankreich vom 14. Juni 2024

[86] In Kraft getreten: 24. Juli 2025

#### b. Vereinbarung von 2014

[87] BBl 2011 3749 Botschaft vom 6. April 2011 zur Ergänzung der am 18. Juni 2010 von der Schweizerischen Bundesversammlung genehmigten Doppelbesteuerungsabkommen

[88] BBl 2012 155 Bundesbeschluss über eine Ergänzung des Doppelbesteuerungsabkommens zwischen der Schweiz und Frankreich vom 23. Dezember 2011

[89] In Krafttreten der Vereinbarung durch Notenaustausch: 30. März 2016

#### c. Zusatzabkommen von 2009

[90] BBl 2009 1631 Botschaft über die Genehmigung eines Zusatzabkommens zum Doppelbesteuerungsabkommen mit Frankreich vom 6. März 2009

[91] BBL 2010 1541 Zusatzbotschaft zur Botschaft vom 6. März 2009 über die Genehmigung eines neuen Zusatzabkommens zum Doppelbesteuerungsabkommen mit Frankreich vom 27. November 2009

[92] AS 2010 5681 Bundesbeschluss über die Genehmigung eines Zusatzabkommens zum Doppelbesteuerungsabkommen zwischen der Schweiz und Frankreich vom 18. Juni 2010

[93] Ratifikation durch Notenaustausch: 4. November 2010

#### d. Zusatzabkommen von 1997

[94] BBl 1997 IV 1141 Botschaft über ein Zusatzabkommen zum Doppelbesteuerungsabkommen mit Frankreich vom 10. September 1997

[95] AS 2000 1935 Bundesbeschluss über eine Änderung des Doppelbesteuerungsabkommens mit Frankreich vom 12. März 1998

[96] Ratifikation durch Notifikation: 7. April / 26. Juni 1998

#### e. Zusatzabkommen von 1969

[97] BBl 1969 II 1474 Botschaft des Bundesrates an die Bundesversammlung über die Genehmigung des Zusatzabkommens zu dem zwischen der Schweiz und Frankreich abgeschlossenen Abkommen zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen vom 15. Dezember 1969

[98] AS 1970 1299 Bundesbeschluss (Genehmigung) vom 4. Juni 1970

[99] Austausch der Ratifikationsurkunden: 24. September 1970

#### f. Abkommen von 1966

[100] BBl 1966 II 577 Botschaft des Bundesrates an die Bundesversammlung über die Genehmigung des zwischen der Schweiz und Frankreich abgeschlossenen Abkommens zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen vom 18. Oktober 1966

[101] AS 1967 1077 Bundesbeschluss (Genehmigung) vom 7. Juni 1967

[102] Austausch der Ratifikationsurkunden: 26. Juli 1967

### 2. Abkommen von 1953 (nicht mehr anwendbar)

[103] Abkommen von 1953 betr. die Einkommens-, Vermögens- und Erbschaftssteuern

[104] BBl 1954 I 364 Botschaft des Bundesrates an die Bundesversammlung über die Genehmigung der zwischen der Schweiz und Frankreich abgeschlossenen Abkommen zur Vermeidung der Doppelbesteuerung vom 19. Februar 1954

[105] AS 1955 109 Bundesbeschluss (Genehmigung beider Abkommen) vom 19. Juni 1954

[106] Austausch der Ratifikationsurkunden: 20. Januar 1955

## III. Verständigungsvereinbarungen von allgemeiner Tragweite

### 1. Grenzgänger

[107] Verständigungsvereinbarung zwischen den zuständigen Behörden der Schweiz und Frankreichs über die Modalitäten der Regelung für die Ausübung von Telearbeit im Rahmen des Abkommens vom 9. September 1966 zwischen der Schweiz und Frankreich zur Vermeidung der Doppelbesteuerung auf dem Gebiet der Steuern vom Einkommen und vom Vermögen und zur Vermeidung von Steuerbetrug und Steuerflucht PDF 87.07 kB 1. Mai 2026

[108] Merkblatt ─ Französisch-schweizerische Verständigungsvereinbarungen über die Regelung der Ausübung von Telearbeit im Rahmen des französisch-schweizerischen Doppelbesteuerungsabkommens vom 9. September 1966 (ausserhalb der Grenzgängervereinbarung vom 11. April 1983) PDF 102.74 kB 1. Mai 2026

[109] Accord amiable conclu entre les autorités compétentes de la Suisse et de la France concernant les dispositions applicables aux revenus visés au 1 de l’article 17 de la Convention du 9 septembre 1966 entre la Suisse et la France en vue d’éliminer les doubles impositions en matière d’impôts sur le revenu et sur la fortune et de prévenir la fraude et l’évasion fiscales (« la Convention ») vom 17.12.2024 PDF 65.22 kB 17. Dezember 2024

[110] Verständigungsvereinbarung zwischen den zuständigen Behörden der Schweiz und Frankreichs über die Modalitäten der Regelung für die Ausübung von Telearbeit im Rahmen des Abkommens vom 9. September 1966 zwischen der Schweiz und Frankreich zur Vermeidung der Doppelbesteuerung auf dem Gebiet der Steuern vom Einkommen und vom Vermögen und zur Vermeidung von Steuerbetrug und Steuerflucht PDF 124.51 kB 22. November 2023

[111] Merkblatt ─ Französisch-schweizerische Verständigungsvereinbarungen über die Regelung der Ausübung von Telearbeit im Rahmen des französisch-schweizerischen Doppelbesteuerungsabkommens vom 9. September 1966 (ausserhalb der Grenzgängervereinbarung vom 11. April 1983) PDF 143.00 kB 8. Mai 2024

[112] Verständigungsvereinbarung zwischen den zuständigen Behörden der Schweiz und Frankreichs über die Modalitäten der Regelung für die Ausübung von Telearbeit im Rahmen der Vereinbarung vom 11. April 1983 zwischen dem Schweizerischen Bundesrat, handelnd im Namen der Kantone Bern, Solothurn, Basel-Stadt, Basel-Landschaft, Waadt, Wallis, Neuenburg und Jura, und der Regierung der FranzösischenRepublik, über die Besteuerung der Erwerbseinkünfte von Grenzgängern PDF 128.66 kB 22. November 2023

[113] Merkblatt ─ Französisch-schweizerische Verständigungsvereinbarungen über die Regelung der Ausübung von Telearbeit im Rahmen der Grenzgängervereinbarung vom 11. April 1983 PDF 181.78 kB 22. November 2023

[114] Accord amiable conclu entre les autorités compétentes de la Suisse et de la France concernant les dispositions applicables aux revenus visés au 1 de l’article 17 de la Convention du 9 septembre 1966 entre la Suisse et la France en vue d’éliminer les doubles impositions en matière d’impôts sur le revenu et sur la fortune et de prévenir la fraude et l’évasion fiscales (« la Convention ») vom 22.12.2022 PDF 147.46 kB 23. Oktober 2023

[115] Verständigungsvereinbarung zwischen den zuständigen Behörden der Schweiz und Frankreichs über die Ausübung von Telearbeit im Rahmen der Vereinbarung vom 11. April 1983 zwischen dem Schweizerischen Bundesrat, handelnd im Namen der Kantone Bern, Solothurn, Basel-Stadt, Basel-Landschaft, Waadt, Wallis, Neuenburg und Jura, und der Regierung der Französischen Republik, über die Besteuerung der Erwerbseinkünfte von Grenzgängern vom 22.12.2022 PDF 120.81 kB 24. November 2023

[116] Accord amiable entre les autorités compétentes de la Suisse et de la France concernant les dispositions applicables aux revenus visés aux 1 et 4 de l’article 17 de la Convention du 9 septembre 1966 entre la Suisse et la France en vue d’éliminer les doubles impositions en matière d’impôts sur le revenu et sur la fortune et de prévenir la fraude et l’évasion fiscales (« la Convention ») unterzeichnet am 27. Oktober 2022 PDF 124.46 kB 23. Oktober 2023

[117] Accord amiable conclu entre les autorités compétentes de la Suisse et de la France concernant les dispositions applicables aux revenus visés aux 1 et 4 de l’article 17 de la Convention du 9 septembre 1966 entre la Suisse et la France en vue d’éliminer les doubles impositions en matière d’impôts sur le revenu et sur la fortune et de prévenir la fraude et l’évasion fiscales (« la Convention ») unterzeichnet am 18. Juli 2022 PDF 99.43 kB 23. Oktober 2023

[118] Déclaration conjointe de la France et de la Suisse concernant la mise en place d’un accord provisoire applicable aux travailleurs transfrontaliers en vue d’aboutir à des règles d’imposition pérennes en matière de télétravail vom 29. Juni 2022 PDF 52.38 kB 23. Oktober 2023

[119] Accord amiable entre les autorités compétentes française et suisse conclu en application du paragraphe 3 de l’article 27 de la Convention entre la France et la Suisse du 9 septembre 1966 en vue d’éliminer les doubles impositions en matière d’impôts sur le revenu et sur la fortune et de prévenir la fraude et l’évasion fiscales unterzeichnet am 7. Dezember 2021 PDF 178.49 kB 23. Oktober 2023

[120] Accord amiable entre les autorités compétentes française et suisse conclu en application du paragraphe 3 de l’article 27 de la Convention entre la France et la Suisse du 9 septembre 1966 en vue d’éliminer les doubles impositions en matière d’impôts sur le revenu et sur la fortune et de prévenir la fraude et l’évasion fiscales PDF 532.39 kB 23. Oktober 2023

[121] Accord amiable entre les autorités compétentes française et suisse conclu en application du paragraphe 3 de l’article 27 de la Convention entre la France et la Suisse du 9 septembre 1966 en vue d’éliminer les doubles impositions en matière d’impôts sur le revenu et sur la fortune et de prévenir la fraude et l’évasion fiscales PDF 371.11 kB 23. Oktober 2023

[122] Accord amiable entre les autorités compétentes française et suisse conclu en application du paragraphe 3 de l’article 27 de la Convention entre la France et la Suisse du 9 septembre 1966 en vue d’éliminer les doubles impositions en matière d’impôts sur le revenu et sur la fortune et de prévenir la fraude et l’évasion fiscales PDF 544.83 kB 23. Oktober 2023

[123] Accord amiable entre les autorités compétentes française et suisse conclu en application du paragraphe 3 de l’article 27 de la Convention entre la France et la Suisse du 9 septembre 1966 en vue d’éliminer les doubles impositions en matière d’impôts sur le revenu et sur la fortune et de prévenir la fraude et l’évasion fiscales PDF 520.34 kB 23. Oktober 2023

[124] Accord amiable entre les autorités compétentes française et suisse conclu en application du paragraphe 3 de l’article 27 de la Convention entre la France et la Suisse du 9 septembre 1966 en vue d’éliminer les doubles impositions en matière d’impôts sur le revenu et sur la fortune et de prévenir la fraude et l’évasion fiscales du 28 août 2020 PDF 450.60 kB 23. Oktober 2023

[125] Accord amiable entre les autorités compétentes française et suisse conclu en application du paragraphe 3 de l’article 27 de la Convention entre la France et la Suisse du 9 septembre 1966 en vue d’éliminer les doubles impositions en matière d’impôts sur le revenu et sur la fortune et de prévenir la fraude et l’évasion fiscales du 16 juillet 2020 PDF 461.54 kB 23. Oktober 2023

[126] En application du paragraphe 3 de l’article 27 de la Convention entre la France et la Suisse du 9 septembre 1966, en vue d’éliminer les doubles impositions en matière d’impôts sur le revenu et sur la fortune et de prévenir la fraude et l’évasion fiscales, les autorités compétentes des deux Etats contractants ont conclu un accord amiable concernant les dispositions applicables aux revenus visés au 1 de l’article 17 de la Convention (« l’Accord ») à la suite des mesures prises dans le contexte de lutte contre la propagation du COVID-19 signé le 13 mai 2020 PDF 401.99 kB 23. Oktober 2023

[127] Solution amiable convenue par échange de lettres de 2005 concernant l’Accord entre le Conseil fédéral suisse et le Gouvernement de la République française relatif à l’imposition des rémunérations des travailleurs frontaliers du 11 avril 1983 PDF 125.22 kB 23. Oktober 2023

[128] Vereinbarung zwischen dem Schweizerischen Bundesrat und der Regierung der Französischen Republik über die Besteuerung der Erwerbseinkünfte von Grenzgängern vom 11. April 1983 PDF 62.69 kB 23. Oktober 2023

### 2. Eröffnung von Zahlungsaufforderungen

[129] Verständigungsvereinbarung zwischen den zuständigen Behörden vom 22. Januar und 11. Februar 2016

[130] Notification des créances fiscales – lettre suisse avec attestation du 22 janvier 2016 (Brief nur auf französisch) PDF 998.05 kB 23. Oktober 2023

[131] Notification des créances fiscales – lettre française sans attestation du 11 février 2016 (Brief nur auf französisch) PDF 860.10 kB 23. Oktober 2023

## IV. Vereinbarungen der Kantone

### 1. Grenzgänger

[132] Vereinbarung zwischen dem schweizerischen Bundesrat (handelnd im Namen der Republik und des Kantons Genf) und der Regierung der französischen Republik über den finanziellen Ausgleich für die in Genf arbeitenden Grenzgänger vom 29. Januar 1973

[133] Accord entre le Conseil fédéral suisse (agissant au nom de la République et canton de Genève) et le Gouvernement de la République française sur la compensation financière relative aux frontaliers travaillant à Genève du 29 janvier 1973 PDF 530.29 kB 23. Oktober 2023

[134] BBl 1983 II 535 Vereinbarung zwischen dem schweizerischen Bundesrat *) und der Regierung der französischen Republik über die Besteuerung der Erwerbseinkünfte von Grenzgängern vom 11. April 1983 In Kraft getreten: 18. Dezember 1986

[135] *) handelnd im Namen der Kantone Bern, Solothurn, Basel-Stadt, Basel-Landschaft, Waadt, Wallis, Neuenburg und Jura.

[136] Merkblatt der Eidgenössischen Steuerverwaltung vom 24. Februar 2005 betreffend die Vereinbarung vom 11. April 1983 über die Besteuerung der Erwerbseinkünfte von Grenzgängern (Definition des Grenzgängers)

[137] Merkblatt Definition des Grenzgängers im Sinne von Artikel 3 der Vereinbarung zwischen der Regierung der Französischen Republik und dem Schweizerischen Bundesrat vom 11. April 1983 PDF 1.02 MB 23. Oktober 2023

### 2. Schenkungen, Erbschaften

[138] SR 0.642.034.91 / AS 1982 297 Vereinbarung zwischen dem schweizerischen Bundesrat *) und der Regierung der französischen Republik über die steuerliche Behandlung von Zuwendungen zu ausschliesslich uneigennützigen Zwecken vom 30. Oktober 1979

[139] *) handelnd im Namen der Kantone Zürich, Bern, Luzern, Uri, Obwalden, Glarus, Zug, Freiburg, Basel-Stadt, Basel-Landschaft, Schaffhausen, Appenzell Ausserrhoden, Appenzell Innerrhoden, St. Gallen, Graubünden, Aargau, Thurgau, Waadt und Neuenburg. Die Kantone Jura, Tessin, Genf und Wallis sind ebenfalls Partei des Vertrages.

[140] In Kraft getreten durch Notenaustausch: 5. Januar 1982

## V. Übersicht über die Auswirkungen des Abkommens

[141] Frankreich PDF 377.28 kB 19. September 2022

## VI. Formulare

### Antrag auf Rückerstattung der schweizerischen Verrechnungssteuer für Berechtigte mit Wohnsitz im Ausland

[142] 83 - Frankreich QDF 119.63 kB 7. September 2026

[143] 83a - Feuille complémentaire à la demande no 83 PDF 43.71 kB 6. Oktober 2023

### Antrag auf Rückerstattung der ausländischen Quellensteuer für Berechtigte mit Wohnsitz in der Schweiz

[144] Formulaire 5000-DE-SD Wohnsitzbescheinigung

[145] Notice 5000-DE-N-SD Erläuterungen für den Gläubiger

[146] Formulaire 5001-DE-SD Festsetzung der Quellensteuer auf Dividenden

[147] Formulaire 5002-DE-SD Festsetzung und Erstattung der einbehaltenen Quellensteuer auf Zinsen

[148] Formulaire 5003-DE-SD Antrag auf Ermässigung der einbehaltenen Quellensteuer auf Lizenzgebühren
