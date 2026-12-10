# Raw capture: "Japan", federal sheet on the effects of the double taxation agreement with Japan, status 1 June 2023, with the Federal Tax Administration's web page for Japan

- Part A, the sheet: "JAPAN", "Stand 1. Juni 2023", by the State Secretariat for International Finance (Staatssekretariat für internationale Finanzfragen SIF, Sektion Bilaterale Steuerfragen und Doppelbesteuerung) in the Federal Department of Finance, in German, 3 pages as a PDF. File: https://www.estv.admin.ch/dam/de/sd-web/BVKujQscyLgg/int-laender-japan-de.pdf (Drive file id 1tKa7qTkO8BsrB4DtpK72yrHRXQut4kTH, 247,821 bytes, sha256 12eca6fd42a5d9c2875b6fb9d46a30bba4b6b8ec1ccc651bff4d8d7b3273c581). The PDF's own properties give the title "Steuerentlastungen auf Grund von Doppelbesteuerungsabkomen - Japan", the author "Staatssekretariat für internationale Finanzfragen SIF", a creation date of 7 June 2023 and a date of change of 13 June 2023.
- Part B, the page that lists it: https://www.estv.admin.ch/de/japan (360,999 bytes, sha256 4aedfc38829b5a1e3c97d269ade442e9b6d003181ade431d5d4969712c58f4d3; the page says "Aktualisiert am 27. Nov. 2026"). It lists the sheet under "III. Übersicht über die Auswirkungen des Abkommens" as "Japan" with the date 13 June 2023 (paragraph 62).
- Retrieved: 2026-12-10, both parts.
- Method, Part A: the characters of the PDF were taken with their positions (the Python library pdfplumber) and put into lines and numbered paragraphs by a script, as for the sheets on the United Kingdom, France and the Netherlands. A space stands only where the file itself has a space character. Lines at the normal line spacing are one paragraph; a larger space starts a new one. A word divided at the end of a line is joined again (18 times). No paragraph runs from one page to the next.
- Web addresses: three web addresses are divided at the end of a line with a hyphen in the print (paragraphs 34, 39 and 40). There the hyphen is kept and the two parts are put together without a space, since the print does not show whether the hyphen belongs to the address: "dienstleistun-gen" in paragraphs 34 and 39, "merk-blaetter.html" in paragraph 40. The web addresses were not opened.
- Headings: the headings with Roman numbers are given as headings of the second level. Headings carry no paragraph number. The line "Übersicht über die Auswirkungen des Abkommens", which is printed as a title above section I, is paragraph 13. The numbered remarks of section II and the numbered and lettered items of section III keep their number or letter at the start of the paragraph; "2. Anträge" is a line of its own in the print and is paragraph 33. Remarks 2 and 4 of section II are each printed as two paragraphs, one for the time to 31 December 2022 and one for the time from 1 January 2023 (paragraphs 26 and 27, 29 and 30). Item a) of section III is printed as four paragraphs (34 to 37).
- The contents (page 1, paragraphs 4 to 12): the entries are printed in two columns of four. Here the left column comes first (paragraphs 5 to 8) and then the right one (9 to 12); each entry is one paragraph. Six entries have a page number in the print, given here after an upright stroke. The entries "Formular 9 (Pensionen etc.)" and "Formular 17 (Zusatzformular)" have none. The file has three pages; the pages 4 to 10 that the contents name, with German translations of the forms 1, 2, 3 and 11, are not in it.
- The table (page 1, paragraphs 14 to 24) has seven columns: kind of income; Japanese tax, its name; rate in percent; relief by the agreement by, in percent; to, in percent; forms; remarks under number. Each row is one numbered paragraph with the cells between upright strokes; a cell that is empty in the print is empty here. The heading is printed in two lines: "japanische Steuer" stands above "Bezeichnung" and "Satz %", "Entlastung durch Abkommen" above "um %" and "auf %", and "Bemerkungen" above "unter Ziff."; here each of the first two is put before the first column it stands above, with a colon, and the last two are one heading. The rows "Dividenden" and "Zinsen (bis 31.12.22)" carry the tax and its rate, and the rows under them, which begin with a dash, carry the relief. In the row for licence fees (paragraph 23) the cell for the forms is printed in two lines, "Formular 3" and under it "+ Formular 17".
- Signs: the dash before five rows of the table is given as "−", as the file has it.
- The footnote: the title carries a footnote call, shown here as {1}. The footnote stands at the foot of page 1 and here as paragraph 41, the last of Part A, beginning "Fussnote 1:".
- Check, Part A: the letters and the digits of the capture, counted character by character, are the same as those of the PDF's characters less what is listed as dropped (5,826 letters and digits, 84 of them dropped), leaving aside the numbers in square brackets and the word "Fussnote" added here. The running text (paragraphs 25 to 40) is also in the same order as the lines of the PDF. A second extraction, by `pdftotext` without options, has the same letters and digits, counted character by character. The table was compared by eye with an image of page 1.
- Dropped, Part A: at the foot of page 1 the office's name and "www.sif.admin.ch"; on all three pages the file mark "047 \ COO", and on pages 2 and 3 the page numbers "2/3" and "3/3". The federal logo is an image and is not captured. Bold and italic type and underlining are not kept.
- Left as printed: "Voll" with a capital letter in paragraph 22 beside "voll" in the other rows; "2.1%" and "10%" without a space in paragraphs 28 and 30 beside "2.1 %" elsewhere; "Steuerbörde" in paragraphs 37 and 38; "Income tax" as the name of the Japanese tax, in English.
- Method, Part B: the page was downloaded and the text of its main part taken, one numbered paragraph for each paragraph or list item, with the page's own headings kept. Links, navigation, the page's own table of contents and the contact block at its end are dropped, and so are four lines that read "Formular als Drucksache bestellen" and one that reads "Snapform Viewer". The page's heading itself, "Japan", is not given a number. In many entries the first words are the label of a link, often a number in the compilation of federal law, and the description follows. An entry for a file ends with the file's type, size and date as the page shows them. Ten entries are in English, with their spelling as on the page (paragraphs 63 to 72).
- Reading aid: the numbers in square brackets were added at capture and are not in the originals. Part A: 1 to 3 the letterhead, title and status, 4 to 12 the contents, 13 the title of the overview, 14 to 24 the table of section I (dividends 15 to 18, interest 19 to 22, licence fees 23, pensions 24), 25 to 31 the five remarks of section II, 32 to 39 section III on the procedure (the rule 32, relief at source 34 to 37, pensions 38, refund 39), 40 section IV, a pointer to the leaflet DA-M, 41 the footnote. Part B: 42 to 72, with the agreement and its changes at 43 to 54, the sheet at 62, the forms for persons resident abroad at 63 to 66 and the Japanese forms for persons resident in Switzerland at 67 to 72.
- Not captured: the agreement of 19 January 1971, the protocols of 2010 and 2021 that amend it and the exchanges of letters that Part B lists; the Japanese forms 1, 2, 3, 9, 11 and 17 that the sheet names; the leaflet DA-M, which is a source of its own in this wiki; versions in other languages, which were not looked for.
- Language: the text is German, with the English name of a tax, and ten entries of Part B are English. It is left as it is. Nothing here is translated.

Everything below this line is the text as published, unedited apart from what is listed above.

---

# Part A. The sheet "Japan", status 1 June 2023

[1] Eidgenössisches Finanzdepartement EFD
Staatssekretariat für internationale Finanzfragen SIF
Sektion Bilaterale Steuerfragen und Doppelbesteuerung

[2] JAPAN{1}

[3] Stand 1. Juni 2023

[4] Inhalt

[5] Übersicht über die Auswirkungen des Abkommens | 1

[6] Anrechnung ausländischer Quellensteuern (siehe Ziff. IV) | 3

[7] Formular 1 (Dividenden) (deutsche Übersetzung) | 4

[8] Formular 2 (Zinsen) (deutsche Übersetzung) | 6

[9] Formular 3 (Lizenzgebühren) (deutsche Übersetzung) | 8

[10] Formular 11 (Rückerstattung) (deutsche Übersetzung) | 10

[11] Formular 9 (Pensionen etc.)

[12] Formular 17 (Zusatzformular)

[13] Übersicht über die Auswirkungen des Abkommens

## I. Ausmass der Entlastungen

[14] Art der Einkünfte | japanische Steuer: Bezeichnung | Satz % | Entlastung durch Abkommen: um % | auf % | Formulare | Bemerkungen unter Ziff.

[15] Dividenden | Income tax | 20 |  |  | Formular 1 | II 1

[16] − auf Beteiligungen von mind. 10 % |  |  | voll | 0 | + Formular 17 | II 2

[17] − an Vorsorgeeinrichtungen |  |  | voll | 0 | + Formular 17 | 

[18] − übrige Fälle |  |  | 10 | 10 |  | 

[19] Zinsen (bis 31.12.22) | Income tax | 20/15 |  |  | Formular 2 | II 3

[20] − Regel |  |  | 10/5 | 10 |  | 

[21] − Ausnahmen |  |  | voll | 0 | + Formular 17 | II 4

[22] Zinsen (ab 01.01.23) | Income tax | 20/15 | Voll | 0 | Formular 2 | II 4

[23] Lizenzgebühren | Income tax | 20 | voll | 0 | Formular 3 + Formular 17 | 

[24] Pensionen und Renten | Income tax | 20 | voll | 0 | Formular 9 | II 5

## II. Besonderheiten

[25] 1. Gemäss innerstaatlichem japanischem Recht unterliegen gewisse Dividenden börsenkotierter Gesellschaften bis zum 31. Dezember 2013 einem Quellensteuersatz von 7 % (zuzüglich eines Zuschlags von 2.1 % = 7.147 %) und ab 1. Januar 2014 einem Satz von 15 % (zuzüglich eines Zuschlags von 2.1 % = 15.315 %).

[26] 2. Bis 31.12.22: Die Reduktion der japanischen Steuer auf Dividenden auf 5 % beziehungsweise auf 0 % können nur Gesellschaften (unter Ausschluss der Personengesellschaften) verlangen, die während sechs Monaten vor Dividendenfälligkeit über mindestens 10 % beziehungsweise 50 % der Stimmrechte an der die Dividenden zahlenden Gesellschaft verfügen.

[27] Ab 01.01.23: Die Reduktion der japanischen Steuer auf Dividenden auf 0 % können nur Gesellschaften (unter Ausschluss der Personengesellschaften) verlangen, die während eines Zeitraums von 365 Tagen einschliesslich des Datums, an dem der Anspruch auf die Dividende ermittelt wird, über mindestens 10 % der Stimmrechte an der die Dividenden zahlenden Gesellschaft verfügen.

[28] 3. Gemäss innerstaatlichem japanischem Recht beträgt die japanische Quellensteuer auf Bank- und Obligationenzinsen, die an nichtansässige Personen gezahlt werden, 15 % (zuzüglich eines Zuschlags von 2.1% = 15.315 %). Auf Darlehenszinsen werden gemäss innerstaatlichem japanischem Recht weiterhin 20 % (zuzüglich eines Zuschlags von 2.1 % = 20.42 %) Quellensteuer erhoben.

[29] 4. Bis 31.12.22: Die Befreiung gilt insbesondere für Zinsen aus Darlehen, welche die Schweiz garantiert, versichert oder mittelbar finanziert, sowie für Zinsen an Banken und Versicherungen und an Vorsorgeeinrichtungen.

[30] Ab 01.01.23: Die allgemeine Regel ist die Befreiung. Nur einige Ausnahmen (z.B. Zinsen, die einnahme- oder verkaufsabhängig sind) bleiben bei einer residualen Besteuerung von 10%.

[31] 5. Keine Entlastung für Pensionen aus früherer Tätigkeit im öffentlichen Dienst Japans, welche eine in der Schweiz ansässige natürliche Person mit japanischer Staatsangehörigkeit bezieht. Dieses Einkommen ist in Japan steuerbar.

## III. Verfahren

[32] 1. In der Regel erfolgt die Entlastung von der japanischen Steuer an der Quelle. Die Rückerstattung ist nur vorgesehen für Fälle, in denen mangels eines Entlastungsantrags die volle japanische Steuer abgezogen worden ist.

[33] 2. Anträge

[34] a) Entlastung an der Quelle von Dividenden, Zinsen und Lizenzgebühren: Vor Fälligkeit der Einkünfte ist für jeden Schuldner ein Entlastungsantrag zu stellen, wobei das Formular 1 für Dividenden, Formular 2 für Zinsen und Formular 3 für Lizenzgebühren zu verwenden ist. Die Anträge sind im Doppel direkt dem japanischen Schuldner oder seiner Zahlstelle einzureichen. Die Formulare können unter folgender Adresse heruntergeladen werden: https://www.estv.admin.ch/estv/de/home/verrechnungssteuer/verrechnungssteuer/dienstleistun-gen/quellensteuer/japan.html

[35] Die kantonalen Steuerbehörden müssen die Ansässigkeit der Empfänger dieser Einkünfte nur dann bestätigen, wenn eine vollständige Befreiung von der japanischen Steuer beantragt wird. Dies geschieht in Bezug auf Dividenden und Zinsen auf den Formularen selber und in Bezug auf Lizenzgebühren mittels einer separaten Ansässigkeitsbescheinigung.

[36] Bei Namenpapieren und bei Lizenzgebühren ist anlässlich der nächsten Fälligkeit nur dann ein neuer Antrag zu stellen, wenn die Angaben gegenüber dem früheren Antrag geändert haben; bei Inhaberpapieren ist für jede Fälligkeit ein Antrag zu stellen.

[37] Erfolgt gemäss Doppelbesteuerungsabkommen auf den entsprechenden Dividenden, Zinsen oder Lizenzgebühren eine vollständige Entlastung von japanischen Quellensteuern, muss den Entlastungsanträgen das Formular 17 beigelegt werden. Das Formular 17 kann auf der Website der japanischen Steuerbörde bezogen werden unter der folgenden Adresse: http://www.nta.go.jp/tetsuzuki/shinsei/annai/joyaku/annai/5320/pdf/tokuten_ch.pdf. Mit dem Formular 17 soll nachgewiesen werden, dass der Empfänger der Einkünfte über einen genügenden Konnex zur Schweiz verfügt.

[38] b) Entlastung an der Quelle von Pensionen und Renten erfolgt mittels Formular 9. Dieses Formular kann auf der Website der japanischen Steuerbörde bezogen werden unter der folgenden Adresse: http://www.nta.go.jp/tetsuzuki/shinsei/annai/joyaku/annai/pdf2/258.pdf. Das Formular bedarf keiner Bestätigung durch die Schweizer Behörden.

[39] c) Rückerstattung: Für die unter Abzug der vollen japanischen Steuer ausbezahlten Erträgnisse kann die Rückerstattung der zu viel erhobenen japanischen Steuer mit Formular 11 verlangt werden; dem Rückerstattungsantrag ist für die gleichen Einkünfte ein Entlastungsantrag für künftige Fälligkeiten beizulegen. Das Formular kann unter der folgenden Adresse heruntergeladen werden: https://www.estv.admin.ch/estv/de/home/verrechnungssteuer/verrechnungssteuer/dienstleistun-gen/quellensteuer/japan.html

## IV. Besondere Entlastungen von den schweizerischen Steuern

[40] Vgl. Ausführungen zur Anrechnung ausländischer Quellensteuern (Merkblatt DA-M). https://www.estv.admin.ch/estv/de/home/verrechnungssteuer/verrechnungssteuer/fachinformationen/merk-blaetter.html

[41] Fussnote 1: Die Daten und Informationen in diesem Dokument dienen ausschliesslich informativen Zwecken, ohne jegliche Garantie seitens der Schweizerischen Eidgenossenschaft für deren Richtigkeit. Dieses Dokument wird periodisch aktualisiert, verbindlich bleiben jedoch einzig die gesetzlichen Bestimmungen, namentlich jene der Doppelbesteuerungsabkommen. Insbesondere in Bezug auf Informationen über das interne Recht des Partnerstaats (beispielsweise Quellensteuertarife und Fristen für die Rückerstattung etc.) sind die Steuerpflichtigen gehalten, die Informationen direkt mit den zuständigen Behörden des Partnerstaats zu prüfen.

---

# Part B. The tax administration's page for Japan ("Japan")

[42] Hier finden Sie das von der Schweiz mit Japan abgeschlossene Doppelbesteuerungsabkommen sowie weitere staatenbezogene Veröffentlichungen.

## I. Abkommen des Bundes

### 1. Abkommen von 1971

[43] SR 0.672.946.31 / AS 1971 1720 Abkommen zwischen der Schweiz und Japan zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen vom 19. Januar 1971

[44] In Kraft getreten: 26. Dezember 1971

### 2. Änderungsprotokoll und Briefwechsel von 2021

[45] AS 2022 686 Protokoll zwischen der Schweiz und Japan zur Änderung des Abkommens vom 19. Januar 1971 zur Vermeidung der Doppelbesteuerung auf dem Gebiet der Steuern vom Einkommen vom 16. Juli 2021

[46] In Kraft getreten: 30. November 2022

### 3. Briefwechsel vom 7. September 2012

[47] AS 2012 6267 / AS 2012 6269 Briefwechsel zwischen dem Schweizerischen Bundesrat und der Regierung von Japan betreffend das Abkommen zwischen der Schweiz und Japan zur Vermeidung der Doppelbesteuerung auf dem Gebiet der Steuern vom Einkommen, unterzeichnet am 19. Januar 1971 in Tokyo, in der Fassung gemäss dem am 21. Mai 2010 in Bern unterzeichneten Protokolls vom 7. September 2012

[48] In Kraft getreten: 7. September 2012

### 4. Briefwechsel vom 15. Mai 2012

[49] AS 2012 4475 Briefwechsel zwischen dem Schweizerischen Bundesrat und der Regierung von Japan betreffend das Abkommen zwischen der Schweiz und Japan zur Vermeidung der Doppelbesteuerung auf dem Gebiet der Steuern vom Einkommen, unterzeichnet am 19. Januar 1971 in Tokyo, in der Fassung gemäss dem am 21. Mai 2010 in Bern unterzeichneten Protokoll vom 15. Mai 2012

[50] In Kraft getreten: 15. Mai 2012

### 5. Änderungsprotokoll und Briefwechsel von 2010

[51] AS 2011 6381 Protokoll zur Änderung des Abkommens zwischen der Schweiz und Japan zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen vom 21. Mai 2010

[52] Briefwechsel vom 21. Mai 2010 zwischen dem Schweizerischen Bundesrat und der Regierung von Japan betreffend das Abkommen zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen unterzeichnet in Tokio am 19. Januar 1971, in der Fassung gemäss dem heute unterzeichneten Protokoll

[53] In Kraft getreten: 30. Dezember 2011

### 6. Notenwechsel von 1971

[54] SR 0.672.946.31 / AS 1971 1735 Notenwechsel vom 19. Januar 1971 *) *) ersetzt durch Briefwechsel vom 21. Mai 2010

## II. Botschaft und Genehmigungsbeschluss

### 1. Protokoll von 2021

[55] BBl 2021 2830 Botschaft zur Genehmigung eines Protokolls zur Änderung des Doppelbesteuerungsabkommens zwischen der Schweiz und Japan vom 17. November 2021

### 2. Protokoll von 2010

[56] BBl 2010 5921 Botschaft zur Genehmigung eines Protokolls zur Änderung des Doppelbesteuerungsabkommens zwischen der Schweiz und Japan vom 25. August 2010

[57] AS 2011 6379 Bundesbeschluss über die Genehmigung eines Protokolls zur Änderung des Doppelbesteuerungsabkommens zwischen der Schweiz und Japan vom 17. Juni 2011

[58] Notenaustausch vom 30. Dezember 2011

### 3. Abkommen von 1971

[59] BBl 1971 I 661 Botschaft des Bundesrates an die Bundesversammlung über die Genehmigung des zwischen der Schweiz und Japan abgeschlossenen Abkommens zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen vom 24. Februar 1971

[60] AS 1971 1719 Bundesbeschluss (Genehmigung) vom 20. September 1971

[61] Austausch der Ratifikationsurkunden: 26. November 1971

## III. Übersicht über die Auswirkungen des Abkommens

[62] Japan PDF 247.82 kB 13. Juni 2023

## IV. Formulare

### Antrag auf Rückerstattung der schweizerischen Verrechnungssteuer für Berechtigte mit Wohnsitz im Ausland

[63] 93 C - Japan - For Companies (body corporate which is treated as body corporate for tax purposes) only QDF 133.92 kB 1. Dezember 2026

[64] 93 G - Japan - For contracting state of Japan or a political subdivision or local authority thereof only QDF 120.32 kB 7. September 2026

[65] 93 I - Japan - For individuals only QDF 143.40 kB 7. September 2026

[66] 93 P - Japan - For pensions funds or pension schemes only QDF 127.57 kB 7. September 2026

### Antrag auf Rückerstattung der ausländischen Quellensteuer für Berechtigte mit Wohnsitz in der Schweiz

[67] Form 1 - Relief from Japanese Income Tax on Dividends

[68] Form 2 - Relief from Japanese Income Tax on Interest

[69] Form 3 - Relief from Japanese Income Tax on Royalties

[70] Form 9 - Relief from Japanese Income Tax (on Pensions, Annuities, etc.)

[71] Form 11 - Application form for refund of the overpaid withholding tax other than redemption of securities and remuneration derived from rendering personal services exercised by an entertainer or a sportsman in accordance with the income tax convention

[72] Form 17 - Limitation on Benefits Article of applicable Income Tax Convention
