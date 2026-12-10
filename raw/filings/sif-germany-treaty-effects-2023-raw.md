# Raw capture: "Bundesrepublik Deutschland", federal sheet on the effects of the double taxation agreement with Germany, status 1 December 2023, with the leaflet on relief from German tax on dividends, interest and royalties (R-D-M, February 2024) and the Federal Tax Administration's web page for Germany

- Part A, the sheet: "Bundesrepublik Deutschland (Stand 1.12.2023)", by the State Secretariat for International Finance (Staatssekretariat für internationale Finanzfragen SIF, Sektion Bilaterale Steuerfragen und Doppelbesteuerung) in the Federal Department of Finance, in German, 1 page as a PDF. File: https://www.estv.admin.ch/dam/de/sd-web/1ZIPMYDHOhvW/int-laender-deutschland-2026-de.pdf (Drive file id 1v-1SbHqqLPJpOaW9Rx6dIprt5_mAuecP, 157,576 bytes, sha256 6c47772b28d520cfa1d45685ac9edd999048453c79b90a549050817d84a0d404). The PDF's own properties give the title "Steuerentlastungen auf Grund von Doppelbesteuerungsabkommen - Deutschland", the author as "Staatsserketariat für internationale Finanzfragen SIF", spelt so, and a creation date of 13 November 2026.
- Part B, the leaflet the sheet points to and names in its contents list: "Merkblatt über die Steuerentlastungen für deutsche Dividenden, Zinsen und Lizenzgebühren", headed "Schweizerisch-deutsches Doppelbesteuerungsabkommen", by the Swiss Federal Tax Administration (Eidgenössische Steuerverwaltung ESTV), in German, 4 pages as a PDF. The foot of its first page reads "605.030.45d" and "R-D-M (2.24)". File: https://www.estv.admin.ch/dam/de/sd-web/Pnb4LYYUAu9K/vst-mb-r-d-m-de.pdf (Drive file id 1jK92iw3sV7Q_8H74Mx4_INqdf4DqD9y2, 159,494 bytes, sha256 7a455c809f476381970e543440a8e720a6349c4d2978573ebde6ae573d59d38f). The PDF's own properties give the author "Eidgenössische Steuerverwaltung ESTV" and a creation date of 6 February 2024.
- Part C, the page that lists both: https://www.estv.admin.ch/de/deutschland (509,088 bytes, sha256 ad00111d9458927011dcb3ee871ed1e29bc3a30a5567007d58bbfb598df22b68; the page says "Aktualisiert am 27. Nov. 2026"). It lists the sheet under "VI. Übersicht über die Auswirkungen des Abkommens" with the date 13 December 2023 (paragraph 163) and the leaflet under "VII. Formulare" with the date 6 February 2024 (paragraph 177).
- Retrieved: 2026-12-10, all three parts.
- The dates of the sheet, then: it states the position on 1 December 2023, the page lists it with a date in December 2023, and the file was made in November 2026 and has "2026" in its name. The leaflet's version mark and its file are of February 2024.
- Why three parts in one capture: the sheet has one page and says that the effects of the agreement on German tax on dividends, interest and royalties are to be found in the leaflet (paragraph 5); its contents list names the leaflet as its third item (paragraph 4). The page is where both were found.
- Method, Part A: the PDF's text was taken with `pdftotext -layout` and put into numbered paragraphs by a script. Lines of one paragraph are joined, and a word divided at the end of a line is joined again. The web address in paragraph 5 is divided over two lines after a hyphen; the two pieces are joined and the hyphen is kept as printed. A page number in the contents list stands after an upright stroke; the third item has none.
- Check, Part A: the letters and the digits of the capture, in order, are the same as those of the PDF's text less what is listed as dropped (2,250 letters and digits, 68 of them dropped), leaving aside the numbers in square brackets and the word "Fussnote" added here. A second extraction without the layout option has the same letters and digits, counted character by character.
- The footnote of Part A: the title carries a footnote call, shown here as {1}. The footnote stands at the foot of the page and here as paragraph 11, beginning "Fussnote 1:".
- Dropped, Part A: at the foot of the page the office's name and "www.sif.admin.ch", and the file mark "047 \ COO". The federal logo is an image and is not captured.
- Method, Part B: the PDF's text lines were taken with their positions (`pdftotext -bbox-layout`) and put into numbered paragraphs by a script. The leaflet is printed in two columns, read here left column first. On page 1, section A is set in two columns of its own above section B, and is read before it. On page 2 the two columns end above the table, which is printed across the page. Lines at the normal line spacing are one paragraph; a larger space starts a new one. A word divided at the end of a line is joined again; the hyphen is kept where "und" or "oder" follows it. That applies to the two web addresses in paragraphs 56 and 58 as well, which are printed over three lines with hyphens at the line ends. One paragraph runs from the foot of the left column of page 1 to the top of the right column and is joined: paragraph 22.
- Headings, Part B: the four lettered headings are given as headings of the second level, those with Roman numbers as the third and those with Arabic numbers as the fourth. Headings carry no paragraph number. Numbered and lettered items of the running text keep their number or letter at the start of the paragraph.
- The table of Part B (page 2, paragraphs 32 to 41) has four columns: kind of income; rate of the German tax in percent; relief by the agreement in percent; remaining German tax in percent. Each row is one numbered paragraph with the cells between upright strokes; a cell that is empty in the print is empty here. The heading row is printed in four lines and stands here in one. The rows "Dividenden" (paragraph 33) and "Zinsen" (paragraph 38) are headings of the rows under them; the row "Dividenden" also carries the rate, 25, for those rows. The small raised figures in the table refer to the four notes under "II. Anmerkungen" (paragraphs 42 to 45) and are shown in braces, as in "25{3}" and "Dividenden{1, 2}". The dashes in the cells are as printed.
- Check, Part B: the letters and the digits of the capture, counted character by character, are the same as those of the PDF's text lines less what is listed as dropped (10,142 letters and digits, 15 of them dropped). Outside the table they are also in the same order as the lines read column by column. A second extraction of the PDF's text, by `pdftotext` without options, has the same letters and digits, counted character by character. The table was compared by eye with an image of page 2.
- Dropped, Part B: at the foot of page 1 the marks "605.030.45d" and "R-D-M (2.24)". The federal coat of arms is an image and is not captured. Bold and italic type are not kept. Two soft hyphens and two tab characters are removed.
- Left as printed, Part B: paragraph 27 is headed "a) Sitz in Deutschland." and then has the wording of the item on abuse, which paragraph 28 repeats under its own catchword; nothing under that heading speaks of a seat in Germany. Also "teueranrechnung" in paragraph 22, "Deutsch- lands" in paragraph 27, "dassdie" in paragraph 28, "vom18." in paragraph 30, "bezogen geworden sind" in paragraph 60, "mit der Steuerbescheinigungen" and the missing space after a full stop in paragraph 62, and "partiarischen" without a comma before it in paragraph 39. The web addresses were not opened.
- Left as printed, Part A: "Rentenversichertungsträger" in paragraph 7 and "mit der zuständigen Behörden" in paragraph 11. The web address in paragraphs 5 and 8 is of an older form of the tax administration's site and was not opened.
- Method, Part C: the page was downloaded and the text of its main part taken, one numbered paragraph for each paragraph or list item, with the page's own headings kept. Links, navigation, the page's own table of contents and the contact block at its end are dropped, and so is one line that reads "Snapform Viewer". The page's heading itself, "Deutschland", is not given a number. In many entries the first words are the label of a link, often a number in the compilation of federal law, and the description follows. An entry for a file ends with the file's type, size and date as the page shows them.
- Reading aid: the numbers in square brackets were added at capture and are not in the originals. Part A: 1 to 3 the letterhead, title and status, 4 the contents list, 5 to 7 section I, 8 section II, 9 and 10 section III, 11 the footnote. Part B: 12 to 14 the letterhead, series and title, 15 to 17 section A, 18 to 31 section B, 32 to 63 section C with the table at 32 to 41, the notes at 42 to 45 and the procedure at 46 to 63, 64 to 67 section D. Part C: 68 to 183, with the forms at 164 to 183.
- Not captured: the agreement of 11 August 1971 and its protocols; the consultation and mutual agreements, the ordinance and the forms that Part C lists; the German forms and pages the leaflet names; versions in other languages, which were not looked for.
- Language: the text is German and is left as it is. Nothing here is translated.

Everything below this line is the text as published, unedited apart from what is listed above.

---

# Part A. The sheet "Bundesrepublik Deutschland", status 1 December 2023

[1] Eidgenössisches Finanzdepartement EFD
Staatssekretariat für internationale Finanzfragen SIF
Sektion Bilaterale Steuerfragen und Doppelbesteuerung

[2] BUNDESREPUBLIK DEUTSCHLAND{1}

[3] (Stand 1.12.2023)

## Inhalt

[4] - Übersicht über die Auswirkungen des Abkommens | 1
- Steueranrechnung | 1
- Merkblatt über die Steuerentlastungen für deutsche Dividenden, Zinsen und Lizenzgebühren

## I. Übersicht über die Auswirkungen des Abkommens

[5] Die Auswirkungen des Abkommens auf die Besteuerung der Dividenden, Zinsen und Lizenzgebühren in Deutschland gehen aus dem Merkblatt über die Steuerentlastungen für deutsche Dividenden, Zinsen und Lizenzgebühren (https://www.estv.admin.ch/estv/de/home/internationales-steuerrecht/international-laender/sif/deutschland.html) hervor. Dieses Merkblatt gibt auch Aufschluss über einige wichtige Besonderheiten, das Verfahren und die Steueranrechnung in der Schweiz.

[6] Ruhegehälter, die an eine in der Schweiz ansässige Person fliessen, können nach dem Abkommen grundsätzlich nur in der Schweiz besteuert werden. Besonderheiten bestehen für Ruhegehälter aus öffentlichem Dienst (Art. 19 Abs. 1 bzw. Abs. 5 des Abkommens) oder auch für Wiedergutmachungsentschädigungen für Kriegshandlungen oder politische Verfolgung (Art. 19 Abs. 7 des Abkommens).

[7] Aufgrund der Änderung der deutschen Besteuerung von Pensionen und Renten seit dem 1.1.2005 sind die Rentenversichertungsträger verpflichtet, die gezahlten Rentenleistungen jährlich der zentralen Zulagenstelle für Altersvermögen zu melden. Die Daten werden von dort den zuständigen Finanzämtern übermittelt. Für Rentenempfänger mit Wohnsitz im Ausland ist zentral das Finanzamt Neubrandenburg zuständig.

## II. Formulare

[8] https://www.estv.admin.ch/estv/de/home/internationales-steuerrecht/international-laender/sif/deutschland.html

## III. Pauschale Steueranrechnung

[9] Vgl. Ausführungen zur Steueranrechnung (Merkblatt DA-M)

[10] DA-M Merkblatt über die Anrechnung ausländischer Quellensteuern

[11] Fussnote 1: Die Daten und Informationen in diesem Dokument dienen ausschliesslich informativen Zwecken, ohne jegliche Garantie seitens der Schweizerischen Eidgenossenschaft für deren Richtigkeit. Dieses Dokument wird periodisch aktualisiert, verbindlich bleiben jedoch einzig die gesetzlichen Bestimmungen, namentlich jene der Doppelbesteuerungsabkommen. Insbesondere in Bezug auf Informationen über das interne Recht des Partnerstaats (beispielsweise Quellensteuertarife und Fristen für die Rückerstattung etc.) sind die Steuerpflichtigen gehalten, die Informationen direkt mit der zuständigen Behörden des Partnerstaats zu prüfen.

---

# Part B. The leaflet "Merkblatt über die Steuerentlastungen für deutsche Dividenden, Zinsen und Lizenzgebühren" (R-D-M), version of February 2024

[12] Schweizerische Eidgenossenschaft / Confédération suisse / Confederazione Svizzera / Confederaziun svizra
Eidgenössisches Finanzdepartement EFD
Eidgenössische Steuerverwaltung ESTV

[13] Schweizerisch-deutsches Doppelbesteuerungsabkommen

[14] Merkblatt über die Steuerentlastungen für deutsche Dividenden, Zinsen und Lizenzgebühren

## A. Allgemeines

[15] 1. Das schweizerisch-deutsche Doppelbesteuerungsabkommen vom 11. August 1971 (DBAD) sieht folgende Entlastungen vor:

[16] a) einerseits eine Entlastung von der deutschen Quellensteuer für Dividenden, Zinsen und Lizenzgebühren (siehe Abschnitt C hiernach);

[17] b) anderseits eine Entlastung von den schweizerischen Steuern zum Ausgleich der nicht rückforderbaren deutschen Steuer auf Dividenden und gewissen Zinsen (Steueranrechnung; siehe Abschnitt D, Ziffer I, hiernach).

## B. Abkommensberechtigung

[18] Die im Abkommen vorgesehenen Entlastungen kann nur beanspruchen, wer in der Schweiz im Sinne des Abkommens ansässig und nicht aus besonderen Gründen vom Abkommen ausgeschlossen ist.

#### 1. Ansässigkeit und Nutzungsrecht im allgemeinen

[19] Die Ansässigkeit einer natürlichen oder juristischen Person bestimmt sich nach dem schweizerischen Steuerrecht. Vorbehalten bleiben die Bestimmungen des Artikels 4 Absätze 2 (Doppelansässigkeit natürlicher Personen), 6 (aufwandbesteuerte Personen), 8 (Doppelansässigkeit Gesellschaften) und 11 DBAD (Treuhänder u. dgl.), und des Verhandlungsprotokolls vom 18. Juni 1971 zu den Artikeln 10 bis 12 DBAD (s. B 4 hienach).

[20] Abkommensberechtigt ist die nutzungsberechtigte Person der Kapitalerträge oder Lizenzgebühren, nicht jedoch ein Treuhänder oder eine andere vorgeschobene Person (Art. 4 Abs. 11 DBAD) oder eine Person, die den Dividenden- oder Zinscoupon ohne das Wertpapier käuflich erworben hat.

#### 2. Sonderbestimmungen für natürliche Personen

[21] a) Aufwandbesteuerte. Eine natürliche Person, die nicht für alle Einkünfte aus Deutschland den normalerweise hierauf geschuldeten Steuern des Bundes, der Kantone und der Gemeinden zum Satze für das gesamte Einkommen unterliegt, gilt für diese Einkünfte nicht als in der Schweiz ansässig (Art. 4 Abs. 6 DBAD); sie hat keinen Anspruch auf Entlastung von deutschen Quellensteuern.

[22] b) Wohnstätte oder Aufenthalt in Deutschland. Eine natürliche Person mit Ansässigkeit im Sinne des Artikels 4 DBAD in der Schweiz, die in Deutschland über eine ständige Wohnstätte verfügt oder dort ihren gewöhnlichen Aufenthalt von mindestens sechs Monaten im Kalenderjahr hat, hat keinen Anspruch auf Entlastung von deutschen Quellensteuern. Sie wird in der Schweiz normal besteuert und erhält die teueranrechnung für Dividenden in gleichem Masse wie andere in der Schweiz ansässige Personen. Im Übrigen wird die Doppelbesteuerung dadurch vermieden, dass die schweizerischen Steuern im Veranlagungsverfahren in Deutschland auf die deutschen Steuern angerechnet werden (Art. 4 Abs. 3 DBAD). Vorbehalten bleibt die Freistellung für Einkünfte gemäss Art. 24 Abs. 1 Ziff. 1 DBAD.

[23] c) Zuzüger. Eine natürliche Person mit Ansässigkeit im Sinne des Artikels 4 DBAD in der Schweiz, die früher während insgesamt mindestens 5 Jahren in Deutschland unbeschränkt steuerpflichtig gewesen ist, hat keinen Anspruch auf Entlastung von deutschen Quellensteuern auf Einkünfte, die im Jahre der Beendigung der unbeschränkten Steuerpflicht in Deutschland oder in den darauf folgenden 5 Kalenderjahren fällig geworden sind. Sie wird in der Schweiz normal besteuert und erhält die Steueranrechnung für Dividenden im gleichen Masse wie andere in der Schweiz ansässige Personen.

[24] Im Übrigen wird eine allfällige Doppelbesteuerung dadurch vermieden, dass die schweizerischen Steuern auf deutschen Einkünften in Deutschland auf Antrag hin auf die deutschen Steuern angerechnet werden.

[25] Diese Sonderbestimmung gilt nicht für Schweizerbürger und nicht für Nichtschweizer, die in die Schweiz gezogen sind, um hier eine echte unselbständige Erwerbstätigkeit auszuüben (Art. 4 Abs. 4 DBAD).

[26] d) Missbrauch. Die innerstaatlichen Rechtsvorschriften zur Verhinderung der Steuerumgehung und Steuerhinterziehung sind anwendbar (Art. 23 Abs. 1 DBAD). Dies bedeutet insbesondere, dass die Bestimmungen des § 42 Abgabenordnung und des § 50d Absatz 3 Einkommenssteuergesetz Deutschlands auch für dieses Abkommen gelten.

#### 3. Sonderbestimmungen für juristische Personen

[27] a) Sitz in Deutschland. Die innerstaatlichen Rechtsvorschriften zur Verhinderung der Steuerumgehung und Steuerhinterziehung sind anwendbar (Art. 23 Abs. 1 DBAD). Dies bedeutet insbesondere, dass die Bestimmungen des § 42 Abgabenordnung und des § 50d Absatz 3 Einkommenssteuergesetz Deutsch- lands auch für dieses Abkommen gelten.

[28] – Missbrauch. Die innerstaatlichen Rechtsvorschriften zur Verhinderung der Steuerumgehung und Steuerhinterziehung sind anwendbar (Art. 23 Abs. 1 DBAD). Dies bedeutet insbesondere, dassdie Bestimmungen des § 42 Abgabenordnung und des § 50d Absatz 3 Einkommenssteuergesetz Deutschlands auch für dieses Abkommen gelten.

#### 4. Kollektiv- und Kommanditgesellschaften

[29] Personengesellschaften gelten nach dem Abkommen nicht als in der Schweiz ansässige Personen.

[30] Indessen können aufgrund des Verhandlungsprotokolls vom18. Juni 1971 schweizerische Kollektiv- und Kommanditgesellschaften Anträge auf Entlastung von deutschen Quellensteuern gemäss den Artikeln 10 bis 12 DBAD stellen, sofern mindestens drei Viertel der Gewinne Personen zufliessen, die in der Schweiz ansässig sind. Als in der Schweiz ansässig gelten nur Personen, die selbst die Entlastung von deutschen Quellensteuern beanspruchen könnten.

[31] In allen übrigen Fällen haben die Gesellschafter der Personengesellschaft für den ihnen zustehenden Anteil an den Einkünften der Personengesellschaft individuelle Anträge zu stellen. Im Fall von juristischen Personen, die Beteiligungen an deutschen Gesellschaften über Personengesellschaften halten und die entsprechenden Voraussetzungen von Artikel 10 Absatz 3 DBAD erfüllen, ist auch eine vollständige Entlastung für Dividenden möglich.

## C. Entlastung von der deutschen Steuer auf Dividenden, Zinsen und Lizenzgebühren

### I. Ausmass der Entlastung

[32] Art der Erträge | Satz der deutschen Steuer % | Entlastung durch Abkommen % | Verbleibende deutsche Steuer %

[33] Dividenden{1, 2} | 25{3} |  | 

[34] – Regel |  | 10 | 15

[35] – Grenzkraftwerk |  | 20 | 5

[36] – Tochtergesellschaft (mindestens 10% während 1. Jahr) |  | voll | 0

[37] – Genussrechte (aktienähnliche){4} |  | — | 25{3}

[38] Zinsen |  |  | 

[39] – von Gewinnobligationen, stillen Beteiligungen partiarischen Darlehen und Genussrechten (obligationenähnliche){4} | 25{3} | — | 25{3}

[40] – übrige | — | — | 0

[41] Lizenzgebühren | 15{3} | voll | 0

### II. Anmerkungen

[42] 1. Gratisaktien unterliegen zurzeit unter bestimmten Voraussetzungen nicht der deutschen Kapitalertragsteuer.

[43] 2. Ausschüttungen von Investmentfonds, die an eine im Ausland ansässige Person gezahlt werden, unterliegen keiner Kapitalertragsteuer in Deutschland. Deutschland erhebt gegenüber inländischen und ausländischen Investmentfonds Körperschaftsteuer auf inländische Beteiligungseinnahmen (im Wesentlichen Dividenden von in Deutschland ansässigen Kapitalgesellschaften), auf inländische Immobilienerträge und auf sonstige inländische Einkünfte (z.B. aus Beteiligungen des Investmentfonds an Personengesellschaften, die in Deutschland eine gewerbliche Tätigkeit ausüben). Es besteht kein Anspruch auf Steueranrechnung für die vom Investmentfonds gezahlte deutsche Körperschaftssteuer.

[44] 3. Die Kapitalertragsteuer erhöht sich um den sogenannten Solidaritätszuschlag von 5.5% des ordentlichen Kapitalertragsteuersatzes. Demnach beträgt die Kapitalertragsteuer 26.375%. Sollte der Kapitalertragsteuersatz künftig erhöht, herabgesetzt oder aufgehoben werden, so wäre der Entlastungsbetrag jeweils entsprechend anzupassen.

[45] 4. Sofern diese Beträge beim Schuldner abzugsfähig sind.

### III. Verfahren

#### 1. Allgemeines

[46] Die Entlastung von den deutschen Steuern erfolgt für Dividenden, Zinsen und Lizenzgebühren im Wege der Rückerstattung oder vorgelagert im Wege der Freistellung. Zuständig ist deutscherseits ausschliesslich das Bundeszentralamt für Steuern, D-53221 Bonn.

[47] Vollständig und sachgerecht ausgefüllte Antragsformulare sind Voraussetzung für eine rasche Bearbeitung.

#### 2. Antragsformulare

[48] Es sind folgende Online-Formulare über das BZStOnline-Portal (BOP) zu verwenden:

[49] Anträge nach § 50c EStG:

[50] – Antrag auf Entlastung (Erstattung/Freistellung) vom deutschen Steuerabzug gem. § 50c EStG (u.a. Lizenzen, Künstler, Sportler)

[51] – Antrag auf Erstattung bzw. Freistellung von Kapitalerträgen nach § 50c bzw. § 44a Abs. 9 Einkommensteuergesetz

[52] – Meldung freigestellter Kapitalerträge

[53] Die Formulare sind abrufbar unter:

[54] www.elster.de/bportal/formulare-leistungen/alleformulare

[55] Die Verwendung der Formulare setzt eine einmalige Registrierung auf dem Portal des Bundeszentralamtes für Steuern BZSt voraus:

[56] www.bzst.de/DE/Unternehmen/Kapitalertraege/Kapitalertragsteuerentlastung/Elektronisches_Antragsverfahren/BOP_Portal/bop_portal_node.html

[57] oder

[58] www.bzst.de/DE/Unternehmen/Abzugsteuern/Abzugsteuerentlastung/Elektronische_Datenuebermittlung/elektronische_datenuebermittlung_node.html

#### 3. Einreichung und Weiterleitung der Formulare

[59] Alle Anträge sind über das BOP elektronisch zu übermitteln.

#### 4. Frist

[60] Die Frist für den Antrag auf Erstattung beträgt vier Jahre nach Ablauf des Kalenderjahres, in dem die Dividenden, Zinsen oder Lizenzgebühren bezogen geworden sind; sie endet nicht vor Ablauf eines Jahres seit dem Zeitpunkt der Entrichtung der Steuer und nicht vor Ablauf der im DBAD vorgesehenen Frist. Die Anträge müssen vor Ablauf der Frist beim Bundeszentralamt für Steuern BZSt eingereicht werden.

#### 5. Belege

[61] Die Anträge sind mit Bescheinigungen über die Ansässigkeit in der Schweiz zu ergänzen. Die Ansässigkeitsbescheinigungen werden vom für den Wohnort zuständigen kantonalen oder kommunalen Steueramt ausgestellt.

[62] Anträge auf Erstattung deutscher Quellensteuern müssen ergänzt werden mit der Steuerbescheinigungen der inländischen (deutschen) Depot-/Zahlstelle gemäss § 50c Absatz 3 Satz 3 EStG bzw. ab 1.1.2025 in Verbindung mit § 45a Absatz 2 EStG durch elektronische Übermittlung veranlasst werden (vgl. BMF-Schreiben vom 20.12.2012).Einem Antrag auf Erstattung der nach § 50a EStG entrichteten Steuer ist die Bescheinigung nach § 50a Abs. 5 Satz 7 EStG beizufügen.

#### 6. Entscheidung des deutschen Bundeszentralamts für Steuern und Rechtsmittel

[63] Das deutsche Bundeszentralamt für Steuern BZSt prüft den Erstattungsantrag und überweist den Erstattungsbetrag an die im Antrag angegebene Adresse. Die Freistellung von der deutschen Quellensteuer wird vom deutschen Bundeszentralamt für Steuern BZSt in der Regel für drei Jahre ausgesprochen. Gegen die Entscheidungen des Bundeszentralamts für Steuern BZSt kann der Rechtsbehelf des Einspruchs innerhalb der im Bescheid genannten Einspruchsfrist eingelegt werden.

## D. Entlastung von schweizerischen Steuern

### I. Steueranrechnung

[64] 1. Für den in Deutschland nicht rückforderbaren Teil der deutschen Steuer (s. C I hievor) kann die begünstigte Person in der Schweiz die Steueranrechnung nach Massgabe der Verordnung des Bundesrates vom 22. August 1967 über die Anrechnung ausländischer Quellensteuern (SR 672.201) beanspruchen.

[65] Bei Beteiligungen natürlicher Personen und bei Beteiligungen juristischer Personen von weniger als 10% wird die deutsche Steuer auf Dividenden von 15% unter bestimmten Voraussetzungen angerechnet. Es wird hierfür auf das von der Eidgenössischen Steuerverwaltung herausgegebene Merkblatt DA-M verwiesen.

[66] 2. Personen, die aufgrund der Artikel 4 und 23 DBAD keine Entlastung von der deutschen Steuer verlangen können, sind auch von der Steueranrechnung ausgeschlossen. Besonderheiten bestehen indessen für die unter B 2 b und c hiervor genannten natürlichen Personen und für die unter B 3 a genannten juristischen Personen und Kollektiv- und Kommanditgesellschaften.

### II. Schweizerische Vermögensteuern

[67] Stille Beteiligungen an einem deutschen Unternehmen, Gewinnobligationen und partiarische Darlehen unterliegen mangels deutscher Vermögensteuer der schweizerischen Vermögensteuer (Art. 22 Abs. 4 DBAD).

---

# Part C. The tax administration's page for Germany ("Deutschland")

[68] Hier finden Sie das von der Schweiz mit Deutschland abgeschlossene Doppelbesteuerungsabkommen sowie weitere staatenbezogene Veröffentlichungen.

## I. Abkommen des Bundes

### 1. Abkommen

[69] AS 50 106 / BS 12 601 Abkommen zwischen der Schweizerischen Eidgenossenschaft und dem Deutschen Reiche zur Vermeidung der Doppelbesteuerung auf dem Gebiete der direkten Steuern und der Erbschaftsteuern vom 15. Juli 1931

[70] BBl 1932 I 90 Note des Auswärtigen Amtes an die Schweizerische Gesandtschaft in Berlin (steuerliche Behandlung der diplomatischen und konsularischen Vertreter der beiden Staaten vom 15. Juli 1931

### 2. Abkommen

[71] AS 1953 134 Abkommen zwischen der Schweizerischen Eidgenossenschaft und der Bundesrepublik Deutschland zum deutschen Lastenausgleich vom 26 August 1952

### 3. Zusatzprotokoll

[72] AS 1957 701 Zusatzprotokoll zum Abkommen zwischen der Schweizerischen Eidgenossenschaft und dem Deutschen Reiche vom 15. Juli 1931 zur Vermeidung der Doppelbesteuerung auf dem Gebiete der direkten Steuern und der Erbschaftsteuern vom 6. Juli 1956

[73] AS 1957 705 Verhandlungsprotokoll zum Zusatzprotokoll vom 6. Juli 1956

### 4. Zusatzprotokoll

[74] AS 1959 322 Zusatzprotokoll zum Abkommen vom 15. Juli 1931 zwischen der Schweizerischen Eidgenossenschaft und dem Deutschen Reiche zur Vermeidung der Doppelbesteuerung auf dem Gebiete der direkten Steuern und der Erbschaftsteuern vom 9. September 1957

[75] AS 1959 331 Notenwechsel betreffend die Anwendung des Zusatzprotokolls vom 9. September 1957 auf das Land Berlin vom 9. September 1957

### 5. Zusatzprotokoll

[76] AS 1959 793 Zusatzprotokoll zum Abkommen vom 15. Juli 1931 zwischen der Schweizerischen Eidgenossenschaft und dem Deutschen Reiche zur Vermeidung der Doppelbesteuerung auf dem Gebiete der direkten Steuern und der Erbschaftsteuern vom 20. März 1959

### 6. Abkommen

[77] n. publ. Abkommen zwischen der Schweizerischen Eidgenossenschaft und der Bundesrepublik Deutschland zur Ergänzung des Abkommens zum deutschen Lastenausgleich vom 26. August 1952 (samt Briefwechsel) vom 16. März 1962

### 7. Abkommen

[78] SR 0.672.913.62 / AS 1972 3075 Abkommen zwischen der Schweizerischen Eidgenossenschaft und der Bundesrepublik Deutschland zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen vom 11. August 1971

[79] SR 0.672.913.62 / AS 1972 3099 Briefwechsel vom 11. August 1971

[80] BBI 1971 II 1476 Verhandlungsprotokolle vom 18. Juni 1971

[81] BBI 1971 II 1479 vom 29. September 1971

[82] n. publ. vom 10. März 1972

[83] n. publ. vom 7. Dezember 2001

[84] n. publ. Verständigungsvereinbarung vom 29. März/19. Mai 1976

[85] n. publ. Verständigungsvereinbarung vom 4./18. April 1989

### 8. Protokoll

[86] AS 1980 1427 Protokoll zu dem Abkommen vom 11. August 1971 zwischen der Schweizerischen Eidgenossenschaft und der Bundesrepublik Deutschland zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen vom 30. November 1978

### 9. Abkommen

[87] SR 0.672.913.61 / AS 1980 1417 Abkommen zwischen der Schweizerischen Eidgenossenschaft und der Bundesrepublik Deutschland zur Vermeidung der Doppelbesteuerung auf dem Gebiet der Nachlass- und Erbschaftsteuern vom 30 November 1978

### 10. Protokoll

[88] SR 0.672.913.621 / AS 1990 1807 Protokoll zu dem Abkommen vom 11. August 19711 zwischen der Schweizerischen Eidgenossenschaft und der Bundesrepublik Deutschland zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen in der Fassung des Protokolls vom 30. November 1978 Abgeschlossen am 17. Oktober 1989 Von der Bundesversammlung genehmigt am 8. Juni 19903 Ratifikationsurkunden ausgetauscht am 31. Oktober 1990 In Kraft getreten am 30. November 1990

### 11. Protokoll

[89] SR 0.672.913.622 / AS 1994 69 Protokoll zu dem Abkommen vom 11. August 1971 zwischen der Schweizerischen Eidgenossenschaft und der Bundesrepublik Deutschland zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen in der Fassung des Protokolls vom 17. Oktober 1989

[90] Abgeschlossen am 21. Dezember 1992

### 12. Protokoll

[91] SR 0.672.913.623 / AS 2003 2530 Revisionsprotokoll zu dem Abkommen vom 11. August 1971 zwischen der Schweizerischen Eidgenossenschaft und der Bundesrepublik Deutschland zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen in der Fassung des Protokolls vom 21. Dezember 1992

[92] Abgeschlossen am 12. März 2002

### 13. Protokoll

[93] AS 2012 825 Protokoll zur Änderung des Abkommens vom 11. August 1971 zwischen der Schweizerischen Eidgenossenschaft und der Bundesrepublik Deutschland zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen in der Fassung des Revisionsprotokolls vom 12. März 2002

[94] Abgeschlossen am 27. Oktober 2010

[95] AS 2012 5261 Verständigungsvereinbarung betreffend die Auslegung von Ziffer 3 Buchstabe b des Protokolls zum Abkommen vom 11. August 1971 zwischen der Schweizerischen Eidgenossenschaft und der Bundesrepublik Deutschland zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen in der Fassung des Revisionsprotokolls vom 27. Oktober 2010

[96] Abgeschlossen am 15. Dezember 2011

## II. Botschaft und Genehmigungsbeschluss

### 1. Abkommen von 1931

[97] BBl 1932 I 41 Botschaft des Bundesrates an die Bundesversammlung über die Genehmigung des zwischen der Schweiz und Deutschland geschlossenen Abkommens zur Vermeidung der Doppelbesteuerung auf dem Gebiete der direkten Steuern und der Erbschaftsteuern vom 19. Januar 1932

[98] AS 50 105 Bundesbeschluss (Genehmigung) vom 16. März 1932

[99] Austausch der Ratifikationsurkunden: 29. Januar 1934

### 2. Abkommen von 1952

[100] Austausch der Ratifikationsurkunden 19. März 1953

### 3. Zusatzprotokoll von 1956

[101] BBl 1956 II 609 Botschaft des Bundesrates an die Bundesversammlung über die Genehmigung eines die deutschen Lastenausgleichsabagen betreuenden Zusatzprotokolls zum schweizerisch-deutschen Doppelbesteuerungsabkommen vom 2. November 1956

[102] AS 1957 699 Bundesbeschluss (Genehmigung) vom 11. Dezember 1956

[103] Austausch der Ratifikationsurkunden: 9. September 1957

### 4. Zusatzprotokoll von 1957

[104] BBl 1957 II 597 Botschaft des Bundesrates an die Bundesversammlung über die Genehmigung des zwischen der Schweizerischen Eidgenossenschaft und der Bundesrepublik Deutschland unterzeichneten Zusatzprotokolls zum schweizerisch-deutschen Doppelbesteuerungsabkommen vom 27. September 1957

[105] AS 1959 321 Bundesbeschluss (Genehmigung) vom 17. Dezember 1957

[106] Austausch der Ratifikationsurkunden: 20. März 1959

### 5. Zusatzprotokoll von 1959

[107] BBl 1959 I 1021 Botschaft des Bundesrates an die Bundesversammlung über die Genehmigung des zwischen der Schweizerischen Eidgenossenschaft und der Bundesrepublik Deutschland unterzeichneten Zusatzprotokolls zum schweizerisch - deutschen Doppelbesteuerungsabkommen vom 3. April 1959

[108] AS 1959 791 Bundesbeschluss (Genehmigung) vom 9. Juni 1959

[109] Austausch der Ratifikationsurkunden: 25. August 1959

### 6. Abkommen von 1962

[110] Austausch der Ratifikationsurkunden: 21. Mai 1964

### 7. Abkommen von 1971

[111] BBl 1971 II 1423 Botschaft des Bundesrates an die Bundesversammlung betreffend Doppelbesteuerungsabkommen mit der Bundesrepublik Deutschland vom 20. Oktober 1971

[112] AS 1972 3074 Bundesbeschluss (Genehmigung) vom 29. November 1972

[113] Austausch der Ratifikationsurkunden: 29. Dezember 1972

### 8. Protokoll von 1978

[114] Austausch der Ratifikationsurkunden: 29. August 1980

### 9. Abkommen von 1978

[115] BBl 1979 I 477 Botschaft über ein Erbschaftsteuerabkommen mit der Bundesrepublik Deutschland vom 31. Januar 1979

[116] AS 1980 1416 Bundesbeschluss (Genehmigung) vom 27. September 1979

[117] Austausch der Ratifikationsurkunden: 29. August 1980

### 10. Protokoll von 1989

[118] BBl 1989 III 1509 Botschaft über ein Protokoll zur Änderung des Doppelbesteuerungsabkommens vom 11. August 1971 mit der Bundesrepublik Deutschland vom 8. November 1989

### 11. Protokoll von 1992

[119] BBl 1993 I 1521 Botschaft über ein Protokoll zur Änderung des Doppelbesteuerungsabkommens mit der Bundesrepublik Deutschland vom 1. März 1993

[120] AS 1994 68 Bundesbeschluss (Genehmigung) vom 6. Oktober 1993

[121] Austausch der Ratifikationsurkunden: 29. November 1993

### 12. Protokoll von 2002

[122] BBl 2002 4287 Botschaft über ein Protokoll zur Änderung des Doppelbesteuerungsabkommens mit der Bundesrepublik Deutschland vom 8. Mai 2002

[123] AS 2003 2529 Bundesbeschluss über ein Protokoll zur Änderung des Doppelbesteuerungsabkommens mit der Bundesrepublik Deutschland vom 9. Dezember 2002

[124] Austausch der Ratifikationsurkunden: 24. März 2003

### 13. Protokoll von 2010

[125] BBl 2011 485 Botschaft zur Genehmigung eines Protokolls zur Änderung des Doppelbesteuerungsabkommens zwischen der Schweiz und Deutschland auf dem Gebiet der Steuern vom Einkommen und vom Vermögen vom 3. Dezember 2010

[126] AS 2012 823 Bundesbeschluss über die Genehmigung eines Protokolls zur Änderung des Doppelbesteuerungsabkommens zwischen der Schweiz und Deutschland auf dem Gebiet der Steuern vom Einkommen und vom Vermögen vom 17. Juni 2011

[127] Austausch der Ratifikationsurkunden: 21. Dezember 2011

## III. Verständigungsvereinbarungen

[128] Konsultationsvereinbarung zu Artikel 15 Absatz 4 des Abkommens vom 11. August 1971 zwischen der Bundesrepublik Deutschland und der Schweizerischen Eidgenossenschaft zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen unterzeichnet am 6. April 2023 PDF 147.54 kB 16. Oktober 2025

[129] Konsultationsvereinbarung zum Abkommen vom 11. August 1971 zwischen der Bundesrepublik Deutschland und der Schweizerischen Eidgenossenschaft zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen betreffend das Verfahren zur Entlastung von im Abzugswege einbehaltenen deutschen Steuern unterzeichnet am 19. Dezember 2022 PDF 85.28 kB 23. Oktober 2023

[130] Konsultationsvereinbarung zum Abkommen vom 11. August 1971 zwischen der Bundesrepublik Deutschland und der Schweizerischen Eidgenossenschaft zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen (DBA) betreffend ganztägig am Wohnsitz verbrachte Arbeitstage von Grenzgängern zur Anwendung der Grenzgängerregelung in Artikel 15a DBA unterzeichnet am 15./18. Juli 2022 PDF 51.93 kB 23. Oktober 2023

[131] Konsultationsvereinbarung zum Abkommen vom 11. August 1971 zwischen der Bundesrepublik Deutschland und der Schweizerischen Eidgenossenschaft zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen betreffend die steuerliche Behandlung des Arbeitslohns sowie staatliche Unterstützungsleistungen an unselbständig Erwerbstätige (Arbeitskraft) während der Massnahmen zur Bekämpfung der COVID-19 Pandemie unterzeichnet am 11. April 2022 PDF 131.82 kB 11. März 2024

[132] Konsultationsvereinbarung zum Abkommen vom 11. August 1971 zwischen der Bundesrepublik Deutschland und der Schweizerischen Eidgenossenschaft zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen betreffend die steuerliche Behandlung des Arbeitslohns sowie staatliche Unterstützungsleistungen an unselbständig Erwerbstätige (Arbeitskraft) während der Massnahmen zur Bekämpfung der COVID-19-Pandemie vom 11. Juni 2020 einschliesslich der Ergänzungen durch die Konsultationsvereinbarungen vom 30. November 2020 und 27. April 2021 unterzeichnet am 21. Juni 2021 PDF 84.10 kB 11. März 2024

[133] Konsultationsvereinbarung zum Abkommen vom 11. August 1971 zwischen der Bundesrepublik Deutschland und der Schweizerischen Eidgenossenschaft zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen betreffend die steuerliche Behandlung des Arbeitslohns sowie staatliche Unterstützungsleistungen an unselbständig Erwerbstätige (Arbeitskraft) während der Massnahmen zur Bekämpfung der COVID-19 Pandemie vom 11. Juni 2020 zur Erweiterung des Anwendungsbereichs auf Auswirkungen hinsichtlich der Betriebsstättenbegründung unterzeichnet am 27. April 2021 PDF 73.03 kB 11. März 2024

[134] Konsultationsvereinbarung zum Abkommen vom 11. August 1971 zwischen der Bundesrepublik Deutschland und der Schweizerischen Eidgenossenschaft zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen zur Verlängerung der Konsultationsvereinbarung vom 11. Juni 2020 betreffend die steuerliche Behandlung von Arbeitslohn sowie staatliche Unterstützungsleistungen während der COVID-19 Pandemie und zur Erweiterung des Anwendungsbereichs auf Beschäftigte im öffentlichen Dienst unterzeichnet am 30. November 2020 PDF 127.48 kB 23. Oktober 2023

[135] Konsultationsvereinbarung zum Abkommen vom 11. August 1971 zwischen der Bundesrepublik Deutschland und der Schweizerischen Eidgenossenschaft zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen betreffend die steuerliche Behandlung des Arbeitslohns sowie staatliche Unterstützungsleistungen an unselbständig Erwerbstätige (Arbeitskraft) während der Massnahmen zur Bekämpfung der COVID-19 Pandemie nachgeführte Fassung, unterzeichnet am 11. Juni 2020 PDF 168.75 kB 11. März 2024

[136] Konsultationsvereinbarung zu Artikel 19 Absatz 4 des Abkommens zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen vom 11. August 1971 (DBA) - Tätigwerden von Bahnpersonal auch ausserhalb des Grenzgebiets unterzeichnet am 8. Mai 2020 PDF 230.57 kB 11. März 2024

[137] Nichtrückkehr eines Grenzgängers aufgrund der Arbeitsausübung nach Artikel 15a Absatz 2 des Abkommens zwischen der Bundesrepublik Deutschland und der Schweizerischen Eidgenossenschaft zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen vom 11. August 1971 (DBA) unterzeichnet am 12. Oktober 2018 PDF 90.60 kB 23. Oktober 2023

[138] Konsultationsvereinbarung vom 25. Juli 2018 zwischen der Schweiz und Deutschland betreffend die Behandlung von Hinterbliebenenleistungen aus der beruflichen Vorsorge des öffentlichen Dienstes unter dem Doppelbesteuerungsabkommen unterzeichnet am 25. Juli 2018 PDF 70.66 kB 23. Oktober 2023

[139] Konsultationsvereinbarung vom 21.12.2016 über die Anwendung von Artikel 19 des Abkommens zwischen der Bundesrepublik Deutschland und der Schweizerischen Eidgenossenschaft zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen vom 11. August 1971 auf Leistungen der schweizerischen beruflichen Vorsorge unterzeichnet am 21. Dezember 2016 PDF 126.12 kB 23. Oktober 2023

[140] Konsultationsvereinbarung über die Durchführung von Schiedsverfahren gemäß Artikel 26 Absatz 5 bis 7 des Abkommens zwischen der Bundesrepublik Deutschland und der Schweizerischen Eidgenossenschaft zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen und vom Vermögen vom 11. August 1971 unterzeichnet am 21. Dezember 2016 Nachgeführte Fassung vom 24. März 2025 PDF 153.20 kB 24. März 2025

[141] Verständigungsvereinbarung vom 13. Juli 2012 betreffend die Behandlung von Bordpersonal unter dem Abkommen zwischen der Schweiz und Deutschland zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern von Einkommen und vom Vermögen vom 11. August 1971 unterzeichnet am 13. Juli 2012 PDF 31.46 kB 23. Oktober 2023

[142] Verständigungsvereinbarung vom 9./16. Juni 2011 betreffend die Behandlung von LKW-Fahrern unter dem Abkommen zwischen der Schweiz und Deutschland zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern von Einkommen und vom Vermögen vom 11. August 1971 unterzeichnet am 16. Juni 2011 PDF 27.76 kB 23. Oktober 2023

[143] Verständigungsvereinbarung vom 18. September 2008 betreffend die Behandlung von leitenden Angestellten unter dem Abkommen zwischen der Schweiz und Deutschland zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern von Einkommen und vom Vermögen vom 11. August 1971 unterzeichnet am 18. September 2008 PDF 24.15 kB 23. Oktober 2023

[144] Verhandlungsprotokoll vom 31. Oktober 2001 betreffend die Behandlung von privatärztlichen Tätigkeiten, Verwaltungskostenumlagen, Sonderbetriebsvermögen und Sonderbetriebseinnahmen sowie Mitarbeiterentsendung unter dem Abkommen zwischen der Schweiz und Deutschland zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern von Einkommen und vom Vermögen vom 11. August 1971 vom 31. Oktober 2001 PDF 23.90 kB 23. Oktober 2023

[145] Verhandlungsprotokoll vom 9. Juni 2000 betreffend die Aufteilung des Arbeitslohns unter dem Abkommen zwischen der Schweiz und Deutschland zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern von Einkommen und vom Vermögen vom 11. August 1971 vom 9. Juni 2000 PDF 20.48 kB 23. Oktober 2023

[146] Verhandlungsprotokoll vom 24. Juni 1999 betreffend die Behandlung von Grenzgänger und Renten aus Betriebsveräusserung unter dem Abkommen zwischen der Schweiz und Deutschland zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern von Einkommen und vom Vermögen vom 11. August 1971 vom 24. Juni 1999 PDF 29.79 kB 23. Oktober 2023

[147] Verhandlungsprotokoll vom 7. Mai 1998 betreffend die Behandlung von Grenzgänger und Unterhaltszahlungen unter dem Abkommen zwischen der Schweiz und Deutschland zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern von Einkommen und vom Vermögen vom 11. August 1971 vom 7. Mai 1998 PDF 29.48 kB 23. Oktober 2023

[148] Verhandlungsprotokoll vom 4. Juni 1997 betreffend die Behandlung von Grenzgänger, im internationalen Transport tätigen Arbeitnehmer und Missbrauch unter dem Abkommen zwischen der Schweiz und Deutschland zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern von Einkommen und vom Vermögen vom 11. August 1971 vom 4. Juni 1997 PDF 30.30 kB 23. Oktober 2023

[149] Verhandlungsprotokoll vom 11. Dezember 1996 betreffend die Behandlung von Vorruhestandsvereinbarungen unter dem Abkommen zwischen der Schweiz und Deutschland zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern von Einkommen und vom Vermögen vom 11. August 1971 vom 11. Dezember 1996 PDF 21.05 kB 23. Oktober 2023

[150] Einführungsschreiben der ESTV vom 6. September 1994 zu Art. 15a des Abkommens zwischen der Schweiz und Deutschland zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern von Einkommen und vom Vermögen vom 11. August 1971 vom 6. September 1994 PDF 170.88 kB 23. Oktober 2023

[151] Verständigungsvereinbarung vom 4. Dezember 1991/28. August 1992/17. März 2010 betreffend die Behandlung von Abfindungszahlungen unter dem Abkommen zwischen der Schweiz und Deutschland zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern von Einkommen und vom Vermögen vom 11. August 1971 vom 17. März 2010 PDF 22.64 kB 23. Oktober 2023

[152] Verhandlungsprotokoll vom 16./30. November 1990 über die Anwendung der Abkommen zwischen der Schweiz und Deutschland zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern von Einkommen und vom Vermögen vom 11. August 1971 und zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Nachlass- und Erbschaftssteuern vom 30. November 1978 nach der deutschen Vereinigung unterzeichnet am 30. November 1990 PDF 18.82 kB 23. Oktober 2023

[153] Verhandlungsprotokoll vom 18. Juni 1971 zum Abkommen zwischen der Schweiz und Deutschland zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern von Einkommen und vom Vermögen vom 11. August 1971 unterzeichnet am 18. Juni 1971 PDF 29.84 kB 23. Oktober 2023

## IV. Ausführungsvorschriften und Kreisschreiben

### 1. Zum Abkommen von 1931/1959

[154] AS 1959 332 Bundesratsbeschluss über die Ausführung des schweizerisch-deutschen Doppelbesteuerungsabkommens (Verfahren zur Entlastung von den Quellensteuern auf Dividenden und Zinsen; Steueranrechnung bei der Wehrsteuer) vom 17. April 1959

[155] AS 1959 797 Bundesratsbeschluss betreffend die Änderung des Bundesratsbeschlusses über die Ausführung des schweizerisch-deutschen Doppelbesteuerungsabkommens vom 21. September 1959

[156] AS 1960 945 Verfügung des Eidgenössischen Finanz- und Zolldepartements über die Anrechnung der deutschen Kapitalertragsteuer auf die eidgenössische Wehrsteuer vom 9. September 1960

[157] BBl 1959 II 670 Kreisschreiben des Bundesrates über das revidierte Doppelbesteuerungsabkommen zwischen der Schweiz und der Bundesrepublik Deutschland vom 2. Oktober 1959

### 2. Zum Abkommen von 1971

[158] AS 2003 1337 Verordnung zum schweizerisch-deutschen Doppelbesteuerungsabkommen vom 30. April 2003

[159] AS 2005 19 Verordnung zum schweizerisch-deutschen Doppelbesteuerungsabkommen; Änderung vom 22. Dezember 2004

[160] n. publ. Kreisschreiben der Eidg. Steuerverwaltung zum schweizerisch-deutschen Doppelbesteuerungsabkommen vom 29. Februar 1972

## V. Vereinbarungen der Kantone

### 1. Aargau

[161] n. publ. Abkommen zwischen dem Reichsminister der Finanzen des Deutschen Reiches und dem Regierungsrat des Kantons Aargau, vertreten durch die Finanzdirektion betreffend die Vermeidung der Doppelbesteuerung von Rheinkraftwerken vom 29. Juli/7. August 1929

### 2. Zürich

[162] n. publ. Abkommen zwischen dem Reichsminister der Finanzen des Deutschen Reiches und dem Regierungsrat des Kantons Zürich, vertreten durch die Finanzdirektion betreffend die Vermeidung der Doppelbesteuerung von Rheinkraftwerken vom 15. Mai/11. Juli 1931

## VI. Übersicht über die Auswirkungen des Abkommens

[163] Deutschland PDF 157.58 kB 13. Dezember 2023

## VII. Formulare

### 1. Antrag auf Rückerstattung der schweizerischen Verrechnungssteuer für Fälligkeiten ab dem 1. Januar 2020

[164] In Deutschland ansässige Personen füllen ihre Rückerstattungsanträge für die Schweizerische Verrechnungssteuer mit Fälligkeit ab dem 1. Januar 2020 nur noch online aus. Klicken Sie auf folgenden ePortal-Link und wählen Sie «Verrechnungssteuer». Sie werden Schritt für Schritt durch den Prozess geführt. Zu Beginn werden Sie aufgefordert, sich zu registrieren.

[165] 85 (elektronisch) – Deutschland (Online-Portal) Gültig für Erträge mit Fälligkeiten ab 1. Januar 2020

[166] eF85 Benutzeranleitung Applikation Verrechnungssteuer Deutschland (VStDE) Rückerstattung für in Deutschland ansässige natürliche und juristische Personen PDF 4.74 MB 30. Oktober 2026

[167] Rückerstattung Verrechnungssteuer Deutschland - Schnittstellendokumentation M2M («Machine-to-Machine») PDF 1.82 MB 17. März 2026

## Verzögerte Rückerstattung

[168] Aufgrund der gestiegenen Anzahl an Anträgen verzögert sich die Rückerstattung. Bei Online Einreichungen finden Sie den Status Ihres Antrags unter «Geschäftsfallübersicht».

[169] Anfragen per Telefon oder E-Mail liefern keine zusätzlichen Informationen.

### 2. Antrag auf Rückerstattung der schweizerischen Verrechnungssteuer für Fälligkeiten bis 31. Dezember 2019

[170] 85 - Deutschland QDF 90.39 kB 7. September 2026

### 3. Antrag auf Entlastung von deutschen Quellensteuern auf Zinsen, Dividenden und Lizenzgebühren

[171] Zur Entlastung von deutschen Kapitalertrags- oder Abzugssteuern sind folgende Anträge nach § 50c EstG zu stellen:

[172] Antrag auf Entlastung (Erstattung/Freistellung) vom deutschen Steuerabzug gem. § 50c EStG (u.a. Lizenzen, Künstler, Sportler)

[173] Antrag auf Erstattung der deutschen Abzugsteuer auf Kapitalerträge nach § 50c Abs. 3 / § 44 Abs. 9 / § 50g Einkommensteuergesetz / § 32 Abs. 6 Körperschaftsteuergesetz in Verbindung mit § 43b EStG oder einem Doppelbesteuerungsabkommen

[174] Antrag auf Freistellung von der deutschen Abzugsteuer auf Kapitalerträge nach § 50c Abs. 2 Einkommensteuergesetz in Verbindung mit § 43b EStG oder einem Doppelbesteuerungsabkommen

[175] Die Formulare sind abrufbar unter: https://www.elster.de/bportal/formulare-leistungen/alleformulare

[176] Die Verwendung der Formulare setzt eine einmalige Registrierung auf dem Portal des Bundeszentralamtes für Steuern BZST voraus: Registrierung

[177] Merkblatt über die Steuerentlastungen von deutschen Dividenden, Zinsen und Lizenzgebühren PDF 159.49 kB 6. Februar 2024

### 4. Formulare für Grenzgänger

[178] Gre-1 Ansässigkeitsbescheinigung für Grenzgänger PDF 51.11 kB 7. Dezember 2023

[179] Gre-3 Bescheinigung des Arbeitgebers über die Nichtrückkehr PDF 383.75 kB 7. Dezember 2023

[180] Anlage zu Gre-3 Aufstellung der Reisetage zur Ermittlung der Nichtrückkehrtage und zur Aufteilung des Arbeitslohns PDF 32.54 kB 7. Dezember 2023

[181] Gre-4 Ansässigkeitsbescheinigung für im Schweizer öffentlichen Dienst beschäftigte Grenzgänger PDF 54.97 kB 7. Dezember 2023

[182] Gre-5 Ansässigkeitsbescheinigung für Hinterbliebene von ehemals im Schweizer öffentlichen Dienst beschäftigten Grenzgängern PDF 178.43 kB 30. Januar 2024

[183] Digital ausfüllbare Formulare für Grenzgänger sind abrufbar unter https://www.formulare-bfinv.de/ffw/content.do (Ordner A-Z => D => Doppelbesteuerung => Schweiz)
