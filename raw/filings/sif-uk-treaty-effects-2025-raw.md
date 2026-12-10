# Raw capture: "Vereinigtes Königreich", federal sheet on the effects of the double taxation agreement with the United Kingdom, status 1 January 2025, with the Federal Tax Administration's web page for the United Kingdom

- Part A, the sheet: "VEREINIGTES KÖNIGREICH", "Stand: 1. Januar 2025", by the State Secretariat for International Finance (Staatssekretariat für internationale Finanzfragen SIF, Sektion Bilaterale Steuerfragen und Doppelbesteuerung) in the Federal Department of Finance, in German, 4 pages as a PDF. File: https://www.estv.admin.ch/dam/de/sd-web/jA0SSSPNGUHl/int-laender-grossbritannien-de.pdf (Drive file id 1kH2LXU4VSRzlIdQ2gIlLIKv30FcNiE73, 214,132 bytes, sha256 bac37f3b93d397c447766c6fc9f23e4e1bc668b83fa7f74d034b9da678a78ab7). The PDF's own properties give the title "Steuerentlastungen auf Grund von Doppelbesteuerungsabkommen - Vereinigtes Königreich", the author "Staatssekretariat für internationale Finanzfragen SIF" and a creation date of 7 April 2025.
- Part B, the page that lists it: https://www.estv.admin.ch/de/vereinigtes-koenigreich (433,244 bytes, sha256 2237796ca76ef72c1c3f84c439a56a750c87f74c8190941289896437f90a82b9; the page says "Aktualisiert am 27. Nov. 2026"). It lists the sheet under "VI. Übersicht über die Auswirkungen des Abkommens" as "Grossbritannien" with the date 7 April 2025 (paragraph 132).
- Retrieved: 2026-12-10, both parts.
- Method, Part A: the characters of the PDF were taken with their positions (the Python library pdfplumber) and put into lines and numbered paragraphs by a script. The usual text extraction of this file (`pdftotext`) puts spaces inside words where the print only has a little more room between two letters, most often after an f, as in "Verf ahren" for "Verfahren". Here a space stands only where the file itself has a space character. Lines at the normal line spacing are one paragraph; a larger space starts a new one. A word divided at the end of a line is joined again (29 times); the hyphen is kept where the next line begins with a capital letter, as in "UK-Switzerland".
- Web addresses: an address that runs over the end of a line is joined, and a hyphen at the end of the line is kept as printed, because the print does not show whether it belongs to the address. That gives "publica-tions" in paragraph 40, "invest-ment" in paragraph 37, "re-ceive" in paragraph 43 and "fachinformatio-nen" in paragraph 46, where the hyphen probably only divides a word, and "si-1978-number", "form-uk-reit", "form-dt-company" and "in-the-uk" in paragraphs 31, 37 and 40, where it probably belongs to the address. The addresses were not opened.
- Headings: the headings with Roman numbers are given as headings of the second level and those with capital letters as the third. Headings carry no paragraph number. The line "Übersicht über die Auswirkungen des Abkommens", which is printed as a title above section I, is paragraph 4. Numbered items keep their number at the start of the paragraph.
- The table (page 1, paragraphs 5 to 22) has seven columns: kind of income; British tax, rate in percent; relief by the agreement from, in percent; to, in percent; forms; other deductions; remarks under number. Each row is one numbered paragraph with the cells between upright strokes; a cell that is empty in the print is empty here. The heading is printed in two lines: "britische Steuer" stands above "Satz %", and "Entlastung durch Abkommen" above the four columns from "von %" to "Andere Abzüge"; here each of the two is put before the first column it stands above, with a colon. The rows "Dividenden" and "Zinsen" are headings of the rows under them. A row that the print sets in by a second step, under "aus UK-REIT" and under the rule for interest, begins with two dashes here. The row of paragraph 22 is printed in two lines. The word "Keine" in that row stands in the column "von %". The hyphens and dashes in the cells are as printed.
- Check, Part A: the letters and the digits of the capture, counted character by character, are the same as those of the PDF's characters less what is listed as dropped (9,955 letters and digits, 92 of them dropped), leaving aside the numbers in square brackets and the word "Fussnote" added here. The running text of pages 2 to 4 (paragraphs 24 to 46) is also in the same order as the lines of the PDF. A second extraction, by `pdftotext` without options, has the same letters and digits, counted character by character. The table was compared by eye with an image of page 1.
- The footnote: the title carries a footnote call, shown here as {1}. The footnote stands at the foot of page 1 and here as paragraph 47, the last of Part A, beginning "Fussnote 1:".
- Dropped, Part A: at the foot of page 1 the office's name and "www.sif.admin.ch"; on every page the file mark "047 \ COO", and on pages 2 to 4 the page numbers "2/4", "3/4" and "4/4". The federal logo is an image and is not captured. Bold and italic type, the wide spacing of the title's letters and underlining are not kept; in paragraph 23 the print underlines "Dividenden" and "keiner Quellensteuer".
- Left as printed: "(Real Investment Trusts = REITs)" in paragraph 24; "hat der HMRC auf ihrer Website" in paragraph 30; the stray quotation mark in "“Double Taxation: UK-Switzerland” “ unter:" and "united-kingdomswitzerland" in the address in paragraph 31; "an die Eidgenössischen Steuerverwaltung" in paragraph 33; "an der ESTV gerichtet" in paragraph 36; "Antragsstellenden" in paragraphs 42 and 45; "DT Company /DTTP 1" in paragraph 15 beside "DTTP1" in the text. The table's remarks column points to numbers "II, A1", "II, A2" and "II, A3" (paragraphs 6, 8 and 9), and section II A has two numbered items (paragraphs 23 and 24).
- Method, Part B: the page was downloaded and the text of its main part taken, one numbered paragraph for each paragraph or list item, with the page's own headings kept. Links, navigation, the page's own table of contents and the contact block at its end are dropped, and so are three lines that read "Formular als Drucksache bestellen" and one that reads "Snapform Viewer". The page's heading itself, "Vereinigtes Königreich", is not given a number. In many entries the first words are the label of a link, often a number in the compilation of federal law, and the description follows. An entry for a file ends with the file's type, size and date as the page shows them.
- Reading aid: the numbers in square brackets were added at capture and are not in the originals. Part A: 1 to 4 the letterhead, title, status and the title of the overview, 5 to 22 the table of section I, 23 to 28 section II (dividends 23 and 24, interest 25, public pensions 26, trusts 27, other income 28), 29 to 45 section III on the procedure (general 29 and 30, the forms DT Individual and DT Company 31 to 33, DTTP1 34 to 36, the UK-REIT forms 37 to 39, R43 40 to 42, R105 43 to 45), 46 section IV on the credit, 47 the footnote. Part B: 48 to 144, with the sheet at 132 and the forms at 133 to 144.
- Not captured: the agreement of 8 December 1977 and its protocols; the mutual agreements, the ordinance and the forms that Part B lists; the British tax authority's forms and pages that the sheet names; versions in other languages, which were not looked for.
- Language: the text is German, with English names of forms and documents, and is left as it is. Nothing here is translated.

Everything below this line is the text as published, unedited apart from what is listed above.

---

# Part A. The sheet "Vereinigtes Königreich", status 1 January 2025

[1] Eidgenössisches Finanzdepartement EFD
Staatssekretariat für internationale Finanzfragen SIF
Sektion Bilaterale Steuerfragen und Doppelbesteuerung

[2] VEREINIGTES KÖNIGREICH{1}

[3] Stand: 1. Januar 2025

[4] Übersicht über die Auswirkungen des Abkommens

## I. Ausmass der Entlastungen

[5] Art der Einkünfte | britische Steuer: Satz % | Entlastung durch Abkommen: von % | auf % | Formulare | Andere Abzüge | Bemerkungen unter Ziff.

[6] Dividenden |  |  |  |  |  | II, A1

[7] − Regel | 0 | - | 15 |  |  | 

[8] − Beteiligungen ab 10 % | 0 | - | - |  |  | II, A2

[9] − aus UK-REIT |  |  |  |  |  | II, A3

[10] − − Regel | 20 | 5 | 15 | UK-REIT DT-Individual |  | 

[11] − − an Vorsorgeeinrichtungen | 20 | 20 | 0 | UK-REIT DT-Company |  | 

[12] Zinsen |  |  |  |  |  | II, B

[13] − Regel | 20 | 20 | 0 |  |  | 

[14] − − an natürliche Personen |  |  |  | DT Individual |  | 

[15] − − an juristische Personen |  |  |  | DT Company /DTTP 1 |  | 

[16] − Ausnahmen | 0 | - | - | R105 / R43 |  | 

[17] Lizenzgebühren | 20 | 20 | 0 |  |  | 

[18] − an natürliche Personen |  |  |  | DT Individual |  | 

[19] − an juristische Personen |  |  |  | DT Company |  | 

[20] Pensionen und Renten | 20 | 20 | 0 | DT Individual |  | 

[21] Einkünfte aus Trusts |  |  |  | R43 | Steuergutschrift | II, D

[22] Übrige im Vereinigten Königreich steuerbare Einkünfte |  | Keine |  | R43 | Persönliche Abzüge | II, E

## II. Besonderheiten

### A. Dividenden

[23] 1. Dividenden aus im Vereinigten Königreich ansässigen Gesellschaften unterliegen gemäss innerstaatlichem Recht keiner Quellensteuer.

[24] 2. Börsenkotierte im Vereinigten Königreich ansässige Immobiliengesellschaften (Real Investment Trusts = REITs) unterliegen einer besonderen Besteuerung. Sie sind in Bezug auf die Gewinne aus ihren Liegenschaften von der britischen Steuer befreit. Ausschüttungen von Dividenden aus solchen Gewinnen unterliegen jedoch einer britischen Quellensteuer von 20 Prozent. In der Schweiz ansässige Personen können auf solchen Dividenden eine Entlastung der britischen Quellensteuer aufgrund von Artikel 10 DBA-UK geltend machen.

### B. Zinsen

[25] Zinsen aus dem Vereinigten Königreich unterliegen gemäss innerstaatlichem Recht einer Quellensteuer von 20 Prozent. Es kommen jedoch viele Ausnahmen zur Anwendung. So wird auf Zinsen an nicht im Vereinigten Königreich ansässige Personen auf britischen Staatsanleihen keine Quellensteuer erhoben. Bei den Unternehmensanleihen unterliegen zum einen Zinsen auf so genannten „quoted Eurobonds“ keiner Quellensteuer. „Quoted Eurobonds“ sind an einer anerkannten Börse kotierte Unternehmensanleihen. Zum anderen darf auf so genannten „short Interest“ keine Quellensteuer erhoben werden. Dabei gelten Zinsen grundsätzlich dann als „short Interest“, wenn die zugrundeliegende Schuld des britischen Unternehmens eine Laufzeit von weniger als einem Jahr aufweist. Schliesslich können nicht im Vereinigten Königreich ansässige Personen mit Guthaben bei einer britischen Bank ausserdem die Bank um quellensteuerfreie Auszahlung ihrer Zinsen ersuchen.

### C. Pensionen aus früherer Tätigkeit im öffentlichen Dienst

[26] Keine Entlastung für Pensionen aus früherer Tätigkeit im öffentlichen Dienst des Vereinigten Königreichs, welche eine in der Schweiz ansässige natürliche Person ohne schweizerische Staatsangehörigkeit bezieht. Dieses Einkommen ist im Vereinigten Königreich steuerbar.

### D. Einkünfte aus Trusts

[27] Die Einkünfte eines britischen Trusts unterliegen im Vereinigten Königreich der Besteuerung. Diese Steuer reduziert den Gesamtbetrag, den der Trust an die Begünstigten („Beneficiaries“) ausschütten kann. Die Ausschüttungen des Trusts an die Begünstigten sind quellensteuerfrei. Hinsichtlich der Besteuerung von nicht im Vereinigten Königreich ansässigen Begünstigten behandelt die britische Steuerbehörde, die HMRC, Trusts hingegen als transparent. Dies bedeutet, dass in der Schweiz ansässige Begünstigte Entlastungen auf den vom Trust - aus dem Vereinigten Königreich stammenden - vereinnahmten Einkünften in Abhängigkeit der Art dieser Einkünfte gewährt bekommen. Handelt es sich bei diesen Einkünften zum Beispiel um Zinsen, sieht Artikel 11 DBA-UK die volle Entlastung von der britischen Quellensteuer vor. Die transparente Betrachtungsweise von Trusts durch die britische Steuerbehörde gibt in der Schweiz ansässigen Begünstigten ausserdem das Anrecht auf Rückerstattung der beim britischen Trust auf dessen Einkünften erhobenen britischen Steuer. Dabei wird eine volle Rückerstattung gewährt, wenn es sich um einen so genannten „interest-in-possession“ Trust handelt. Bei einem solchen Trust haben die Begünstigten einen unmittelbaren Anspruch auf die Einkünfte des Trusts. Handelt es sich hingegen um einen so genannten „discretionary, accumulation or maintenance“ Trust, besteht kein Anspruch auf volle Rückerstattung; vielmehr können die Begünstigten in diesem Fall nur einen Teil der beim Trust erhobenen britischen Steuern zurückfordern.

### E. Übrige im Vereinigten Königreich steuerbare Einkünfte

[28] Sofern es sich nicht ausschliesslich um Einkünfte aus Dividenden, Zinsen oder Lizenzgebühren (oder Einkünfte aus mehreren dieser Quellen) handelt, können in der Schweiz ansässige Personen, die auf Grund des Abkommens im Vereinigten Königreich steuerbare Einkünfte erzielen, die gleichen persönlichen Abzüge, Entlastungen und Ermässigungen von der britischen Einkommenssteuer geltend machen, wie sie Personen mit britischer Staatsangehörigkeit zugestanden werden, die nicht im Vereinigten Königreich wohnen.

## III. Verfahren

### A. Allgemeine Bemerkungen

[29] 1. Die Verfahren für Steuerentlastungen und Abzüge für die verschiedenen Arten von Einkünften werden durch die zu verwendenden Formulare wesentlich beeinflusst. Die Angaben betreffend die zu benützenden Formulare sind in der Tabelle unter Ziffer I aufgeführt. Die Formulare werden auf der Website der britischen Steuerbehörde, des HMRC, zur Verfügung gestellt.

[30] 2. Zusätzlich zu den Formularen hat der HMRC auf ihrer Website Erläuterungen zum Ausfüllen der jeweiligen Formulare veröffentlicht. Dort oder auf den Formularen selber sind auch Angaben über einzuhaltende Fristen oder den Formularen beizulegende Belege oder andere Dokumente enthalten.

### B. Formulare DT Individual / DT Company

[31] 1. Der Zugang zum Formular DT Individual erfolgt über das Dokument “Double Taxation: UK-Switzerland” “ unter: https://www.gov.uk/government/publications/double-taxation-united-kingdomswitzerland-si-1978-number-1408-and-protocols-form-switzerland-individual und zum Formular DT Company unter: https://www.gov.uk/government/publications/international-tax-double-taxation-treaty-relief-form-dt-company

[32] 2. Die Entlastung von den britischen Steuern auf Zinsen, Lizenzgebühren, Pensionen und Renten aus dem Vereinigten Königreich erfolgt entweder durch Befreiung an der Quelle oder spätere Rückerstattung. Bei beiden Verfahren müssen die gleichen Formulare verwendet werden. Um die abkommensrechtliche Entlastung von den britischen Steuern zu erhalten, sind folgende Formulare zu verwenden: Formular DT Company für Zinsen und Lizenzgebühren, die eine juristische Person erhält, und Formular DT Individual für Zinsen, Lizenzgebühren, Pensionen und Renten, die von natürlichen Personen bezogen werden.

[33] 3. Der ausgefüllte Antrag (DT Individual oder DT Company) ist an die zuständige kantonale Steuerbehörde zu senden, welche die erforderliche Bestätigung anbringt. Nach Unterzeichnung des Formulars durch die kantonale Steuerverwaltung leitet der Steuerpflichtige den Antrag an die Eidgenössischen Steuerverwaltung weiter. Die Eidgenössische Steuerverwaltung nimmt ihrerseits eine Bestätigung vor und schickt anschliessend das Formular an die zuständige Stelle der britischen Steuerbehörde, HMRC.

### C. Formular DTTP1

[34] 1. Der Zugang zum Formular DTTP1 erfolgt über das Dokument „Double Taxation Treaty Passport Scheme“ unter: https://www.gov.uk/guidance/double-taxation-treaty-passport-scheme.

[35] 2. Das Formular DTTP1 wird im Zusammenhang mit dem Verfahren mit der Bezeichnung „DT Treaty Passport Scheme“ oder kurz „DTTP“ verwendet. Mit diesem Formular kann ein ausländisches Unternehmen beim HMRC einen so genannten „Treaty Passport“ beantragen. Die „Treaty Passport“-Inhaber werden in ein öffentlich zugängliches Register des HMRC eingetragen. Zahlt ein britisches Unternehmen Zinsen an ein ausländisches Unternehmen, das „Treaty Passport“-Inhaber ist, profitiert es von einer schnelleren und effizienteren Gewährung der entsprechenden abkommensrechtlichen Quellensteuerentlastungen.

[36] 3. Die kantonale Steuerbehörde muss die Ansässigkeit des Schweizer Unternehmens bestätigen. Dies geschieht entweder auf dem Formular DTTP1 direkt oder mittels einer separaten Ansässigkeitsbescheinigung. Wie bei den DT-Formularen muss der Antrag an der ESTV gerichtet werden, die sich dann um die Weiterleitung an HMRC kümmert. Die Gültigkeit eines „Treaty Passport“ beträgt fünf Jahre.

### D. Formulare UK-REIT DT Individual / UK-REIT DT Company

[37] 1. Der Zugang zu den Formularen UK-REIT DT Individual und UK-REIT DT Company erfolgt über das Dokument „Double Taxation: UK Real Estate Investment Trusts (Form UK-REIT DT-Individual)“ unter: https://www.gov.uk/government/publications/double-taxation-uk-real-estate-investment-trusts-form-uk-reit-dt-individual bzw. über das Dokument „International Tax: UK Real Estate Investment Trusts (Form UK-REIT DT-Company)” unter: https://www.gov.uk/government/publications/international-tax-uk-real-estate-invest-ment-trusts-form-uk-reit-dt-company

[38] 2. Die Entlastung von der britischen Quellensteuer auf solchen Dividenden erfolgt ausschliesslich mittels späterer Rückerstattung und nicht mittels Herabsetzung an der Quelle.

[39] 3. Das ausgefüllte Formular (UK-REIT DT Individual oder UK-REIT DT Company) ist an die zuständige kantonale Steuerbehörde zu senden, welche die erforderliche Bestätigung anbringt und das Formular der Eidgenössischen Steuerverwaltung übermittelt. Die Eidgenössische Steuerverwaltung schickt anschliessend das Formular an die zuständige Stelle der britischen Steuerbehörde, des HMRC.

### E. Formular R43

[40] 1. Der Zugang zum Formular R43 erfolgt über das Dokument „R43 - Claim to personal allowances and tax repayment by an individual not resident in the UK“ unter: https://www.gov.uk/government/publica-tions/income-tax-claim-to-personal-allowances-and-tax-repayment-by-an-individual-not-resident-in-the-uk-r43.

[41] 2. Mit diesem Formular können in bestimmten Fällen persönliche Abzüge und Steuergutschriften in Bezug auf das jeweilige britische Steuerjahr (6. April bis 5. April) geltend gemacht werden.

[42] 3. Das Formular bedarf keiner Bestätigung durch die kantonale Steuerbehörde, sondern ist vom Antragsstellenden selber dem HM Revenue & Customs, Saxon House, 1 Causeway Lane, Leicester, England, LE1 4AA einzureichen.

### F. Formular R105

[43] 1. Der Zugang zum Formular R105 erfolgt unter: https://www.gov.uk/government/publications/income-tax-application-for-a-not-resident-saver-to-re-ceive-interest-without-tax-taken-off-r105

[44] 2. Mit diesem Formular können nicht im Vereinigten Königreich ansässige Personen eine britische Bank um quellensteuerfreie Auszahlung ihrer Zinsen ersuchen.

[45] 3. Das Formular bedarf keiner Bestätigung durch die kantonale Steuerbehörde, sondern ist vom Antragsstellenden selber der Bank einzureichen.

## IV. Anrechnung ausländischer Quellensteuern

[46] Vgl. Ausführungen zur Anrechnung ausländischer Quellensteuern (Merkblatt DA-M). https://www.estv.admin.ch/estv/de/home/verrechnungssteuer/verrechnungssteuer/fachinformatio-nen/merkblaetter.html

[47] Fussnote 1: Die Daten und Informationen in diesem Dokument dienen ausschliesslich informativen Zwecken, ohne jegliche Garantie seitens der Schweizerischen Eidgenossenschaft für deren Richtigkeit. Dieses Dokument wird periodisch aktualisiert, verbindlich bleiben jedoch einzig die gesetzlichen Bestimmungen, namentlich jene der Doppelbesteuerungsabkommen. Insbesondere in Bezug auf Informationen über das interne Recht des Partnerstaats (beispielsweise Quellensteuertarife und Fristen für die Rückerstattung etc.) sind die Steuerpflichtigen gehalten, die Informationen direkt mit den zuständigen Behörden des Partnerstaats zu prüfen.

---

# Part B. The tax administration's page for the United Kingdom ("Vereinigtes Königreich")

[48] Hier finden Sie das von der Schweiz mit Grossbritannien abgeschlossene Doppelbesteuerungsabkommen sowie weitere staatenbezogene Veröffentlichungen.

## I. Abkommen des Bundes

### 1. Einkommenssteuerabkommen von 1977

[49] SR 0.672.936.712 / AS 1978 1465 Abkommen zwischen der Schweizerischen Eidgenossenschaft und dem Vereinigten Königreich von Grossbritannien und Nordirland zur Vermeidung der Doppelbesteuerung auf dem Gebiet der Steuern vom Einkommen

[50] Abgeschlossen: 8. Dezember 1977 In Kraft getreten: 7. Oktober 1978

#### Änderungsprotokoll von 2017

[51] AS 2019 3295 Protokoll zwischen dem Schweizerischen Bundesrat und der Regierung des Vereinigten Königreichs von Grossbritannien und Nordirland zur Änderung des Abkommens zur Vermeidung der Doppelbesteuerung auf dem Gebiet der Steuern vom Einkommen, unterzeichnet in London am 8. Dezember 1977, in der Fassung gemäss den am 5. März 1981 in London, am 17. Dezember 1993 in Bern, am 26. Juni 2007 in London und am 7. September 2009 in London unterzeichneten Protokollen

[52] Abgeschlossen: 30. November 2017 In Kraft getreten durch Notenaustausch: 19. Juli 2019

#### Briefwechsel von 2012

[53] AS 2013 131 Briefwechsel zwischen dem Schweizerischen Bundesrat und der Regierung des Vereinigten Königreichs von Grossbritannien und Nordirland betreffend das Abkommen zwischen der Schweizerischen Eidgenossenschaft und dem Vereinigten Königreich von Grossbritannien und Nordirland zur Vermeidung der Doppelbesteuerung auf dem Gebiet der Steuern vom Einkommen, unterzeichnet am 8. Dezember 1977 in London, in der Fassung gemäss den am 5. März 1981 in London, am 17. Dezember 1993 in Bern, am 26. Juni 2007 in London und am 7. September 2009 in London unterzeichneten Protokollen

[54] Unterzeichnet: 6. Mai 2012 In Kraft getreten durch Notenaustausch am 19. Dezember 2012

#### Änderungsprotokoll von 2009

[55] AS 2011 53 Protokoll zur Änderung des Abkommens zwischen der Schweizerischen Eidgenossenschaft und dem Vereinigten Königreich von Grossbritannien und Nordirland zur Vermeidung der Doppelbesteuerung auf dem Gebiet der Steuern vom Einkommen, unterzeichnet in London am 8. Dezember 1977, in der Fassung gemäss den am 5. März 1981 in London, am 17. Dezember 1993 in Bern und am 26. Juni 2007 in London unterzeichneten Protokollen Revisionsprotokoll und Notenwechsel von 2007

[56] Abgeschlossen am 7. September 2009 In Kraft getreten durch Notenaustausch am 15. Dezember 2010

#### Revisionsprotokoll und Notenwechsel von 2007

[57] AS 2009 843 Revisionsprotokoll zwischen der Schweizerischen Eidgenossenschaft und dem Vereinigten Königreich von Grossbritannien und Nordirland zur Änderung des Abkommens zur Vermeidung der Doppelbesteuerung auf dem Gebiet der Steuern vom Einkommen, unterzeichnet in London am 8. Dezember 1977, in der Fassung gemäss dem Protokoll, das in London am 5. März 1981 unterzeichnet worden ist, und gemäss dem Protokoll, das in Bern am 17. Dezember 1993 unterzeichnet worden ist

[58] Abgeschlossen am 26. Juni 2007 In Kraft getreten durch Notenaustausch: 22. Dezember 2008

[59] AS 2009 852 Notenwechsel* zwischen dem Schweizerischen Bundesrat und der Regierung des Vereinigten Königreichs von Grossbritannien und Nordirland betreffend das Abkommen zur Vermeidung der Doppelbesteuerung auf dem Gebiet der Steuern von Einkommen, unterzeichnet in London am 8. Dezember 1977, in der Fassung gemäss dem Protokoll, das in London am 5. März 1981 unterzeichnet worden ist, gemäss dem Protokoll, das in Bern am 17. Dezember 1993 unterzeichnet worden ist und gemäss dem Protokoll, das in London am 26. Juni 2007 unterzeichnet worden ist vom 26. Juni 2007

[60] In Kraft getreten durch Notenaustausch am 22. Dezember 2008

[61] *Aufgehoben durch das Änderungsprotokoll vom 7. September 2009

#### Änderungsprotokoll von 1993

[62] AS 1995 3149 Protokoll zwischen der Schweizerischen Eidgenossenschaft und dem Vereinigten Königreich von Grossbritannien und Nordirland zur Änderung des am 8. Dezember 1977 in London unterzeichneten Abkommens zur Vermeidung der Doppelbesteuerung auf dem Gebiet der Steuern vom Einkommen in der Fassung des am 5. März 1981 unterzeichneten Protokolls

[63] Abgeschlossen am 17. Dezember 1993 In Kraft getreten am 19. Dezember 1994

#### Änderungsprotokoll von 1981

[64] AS 1982 900 Protokoll zwischen der Schweizerischen Eidgenossenschaft und dem Vereinigten Königreich von Grossbritannien und Nordirland zur Änderung des am 8. Dezember 1977 in London unterzeichneten Abkommens zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen

[65] Abgeschlossen am 5. März 1981 In Kraft getreten am 10. Mai 1982

### 2. Einkommensteuerabkommen von 1954/1974

[66] [Durch das Abkommen von 1977 (Art. 28 Abs. 4) aufgehoben. Einzelne Bestimmungen des Abkommens von 1954 gelten für gewisse Gebiete weiter.]

[67] SR 0.672.936.711 / AS 1955 319 Abkommen zwischen der Schweizerischen Eidgenossenschaft und dem Vereinigten Königreich von Grossbritannien und Nordirland zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen vom 30. September 1954

#### Zusatzprotokoll von 1974

[68] AS 1975 860 Zusatzprotokoll zwischen der Schweizerischen Eidgenossenschaft und dem Vereinigten Königreich von Grossbritannien und Nordirland zur Änderung des am 30. September 1954 in London unterzeichneten Abkommens zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen, in der Fassung des am 14. Juni 1966 in London unterzeichneten Protokolls vom 2. August 1974

#### Änderungsprotokoll von 1966

[69] AS 1966 1619 Protokoll zwischen der Schweizerischen Eidgenossenschaft und dem Vereinigten Königreich von Grossbritannien und Nordirland zur Änderung des am 30. September 1954 in London unterzeichneten Abkommens zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen vom 14. Juni 1966

### 3. Ausdehnung des Einkommensteuerabkommens von 1954

[70] SR 0.672.936.711.1 / AS 1964 698 Notenwechsel zwischen der Schweizerischen Eidgenossenschaft und dem Vereinigten Königreich von Grossbritannien und Nordirland betreffend das Abkommen zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen vom 30. September 1954 (Ausdehnung auf überseeische britische Gebiete) vom 20./26. August 1963

[71] AS 1977 2433 Liste der Gebiete auf die die Notenwechsel anwendbar sind (Stand 1. Dezember 1977)

[72] AS 1961 1035 Notenwechsel zwischen der Schweiz und dem Vereinigten Königreich von Grossbritannien und Nordirland betreffend das Abkommen zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen vom 30. September 1954 (Anwendung auf die Föderation von Rhodesien und Njassaland) vom 30. Mai 1961

[73] AS 1977 2433 Liste der Gebiete auf die die Notenwechsel anwendbar sind (Stand 1. Dezember 1977)

### 4. Erbschaftssteuerabkommen von 1993

[74] SR 0.672.936.73 / AS 1995 3152 Abkommen zwischen der Schweizerischen Eidgenossenschaft und dem Vereinigten Königreich von Grossbritannien und Nordirland zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Nachlass- und Erbschaftssteuern mit Protokoll vom 17. Dezember 1993

[75] In Kraft getreten: 6. März 1995

### 5. Erbschaftsteuerabkommen von 1956

[76] [Durch das Abkommen von 1993 (Art. 15 Abs. 3) aufgehoben. Das Abkommen von 1956 findet auf gewisse Fälle weiterhin Anwendung (Art. 15 Abs. 4 des Abkommens von 1993).]

[77] SR 0.672.936.72 / AS 1957 182 Abkommen zwischen der Schweizerischen Eidgenossenschaft und dem Vereinigten Königreich von Grossbritannien und Nordirland zur Milderung der Doppelbesteuerung auf dem Gebiete der Erbschaftssteuern vom 12. Juni 1956

[78] In Kraft getreten: 25. Februar 1957

### 6. Abkommen über Zusammenarbeit im Steuerbereich

[79] SR 0.672.936.74 / AS 2013 135 Abkommen zwischen der Schweizerischen Eidgenossenschaft und dem Vereinigten Königreich von Grossbritannien und Nordirland über die Zusammenarbeit im Steuerbereich (mit Anhang, Erklärung und Protokoll) vom 6. Oktober 2011

[80] BBL 2012 5215 Protokoll zur Änderung des am 6. Oktober 2011 in London unterzeichneten Abkommens zwischen der Schweizerischen Eidgenossenschaft und dem Vereinigten Königreich von Grossbritannien und Nordirland über die Zusammenarbeit im Steuerbereich

[81] In Kraft getreten: 1. Januar 2013

## II. Botschaft und Genehmigungsbeschluss

### 1. Einkommensteuerabkommen von 1977

#### 1.a. Änderungsprotokoll von 2017

[82] BBl 2018 5507 Botschaft zur Genehmigung eines Protokolls zur Änderung des Doppelbesteuerungsabkommens zwischen der Schweiz und dem Vereinigten Königreich vom 22. August 2018

[83] AS 2019 3293 Bundesbeschluss über die Genehmigung eines Protokolls zur Änderung des Doppelbesteuerungsabkommens zwischen der Schweiz und dem Vereinigten Königreich vom 22. März 2019

[84] Notenaustausch: 19. Juli 2019

#### 1.b. Änderungsprotokoll von 2009

[85] BBl 2010 259 Botschaft zur Genehmigung eines Protokolls zur Änderung des Doppelbesteuerungsabkommens zwischen der Schweiz und dem Vereinigten Königreich von Grossbritannien und Nordirland vom 27. November 2009

[86] AS 2011 51 Bundesbeschluss über die Genehmigung eines Protokolls zur Änderung des Doppelbesteuerungsabkommens zwischen der Schweiz und dem Vereinigten Königreich von Grossbritannien und Nordirland vom 18. Juni 2010

[87] Notenaustausch: 15.Dezember 2010

#### 1.c. Revisionsprotokoll von 2007

[88] BBl 2008 7655 Botschaft über ein Protokoll zur Änderung des Doppelbesteuerungsabkommens mit dem Vereinigten Königreich von Grossbritannien und Nordirland vom 27. August 2008

[89] AS 2009 841 Bundesbeschluss über die Genehmigung eines Protokolls zur Änderung des Doppelbesteuerungsabkommens mit dem Vereinigten Königreich von Grossbritannien und Nordirland vom 16. Dezember 2008

[90] Notenaustausch: 22. Dezember 2008

#### 1.d. Protokoll von 1993

[91] BBl 1994 II 457 Botschaft über ein Protokoll zur Änderung des Doppelbesteuerungsabkommens mit Grossbritannien vom 23. Februar 1994

[92] AS 1995 3148 Bundesbeschluss (Genehmigung) vom 21. September 1994

[93] Notenaustausch: 19. Dezember 1994

#### 1.e. Protokoll von 1981

[94] BBl 1981 II 1281 Botschaft über ein Protokoll zur Änderung des Doppelbesteuerungsabkommens mit Grossbritannien vom 1. Juli 1981

[95] AS 1982 899 Bundesbeschluss (Genehmigung)

[96] Austausch der Ratifikationsurkunden: 10. Mai 1982

#### 1.f. Abkommen von 1977

[97] BBl 1978 I 209 Botschaft über ein Doppelbesteuerungsabkommen mit Grossbritannien vom 11. Januar 1978

[98] AS 1978 1464 Bundesbeschluss (Genehmigung) vom 16. Juni 1978

[99] Austausch der Ratifikationsurkunden: 6. September 1978

### 2. Einkommensteuerabkommen von 1954

#### 2.a. Zusatzprotokoll von 1974

[100] BBl 1974 II 477 Botschaft des Bundesrates an die Bundesversammlung über eine Änderung des Doppelbesteuerungsabkommens mit Grossbritannien vom 28. August 1974

[101] AS 1975 859 Bundesbeschluss (Genehmigung) vom 11. März 1975

[102] Austausch der Ratifikationsurkunden: 30. April 1975

#### 2.b. Protokoll von 1966

[103] BBl 1966 I 1309 Botschaft des Bundesrates an die Bundesversammlung über die Genehmigung des zwischen der Schweiz und Grossbritannien unterzeichneten Protokolls zur Änderung des Doppelbesteuerungsabkommens von 1954 vom 12. Juli 1966

[104] AS 1966 1617 Bundesbeschluss (Genehmigung) vom 17. Dezember 1966

[105] Austausch der Ratifikationsurkunden: 20. Dezember 1966

#### 2.c. Abkommen von 1954

[106] BBl 1954 II 689 Botschaft des Bundesrates an die Bundesversammlung über die Genehmigung des zwischen der Schweiz und Grossbritannien abgeschlossenen Abkommens zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen vom 22. Oktober 1954

[107] AS 1955 317 Bundesbeschluss (Genehmigung) vom 13. Dezember 1954

[108] Austausch der Ratifikationsurkunden: 23. Februar 1955

### 3. Erbschaftssteuerabkommen von 1993

[109] BBl 1994 II 464 Botschaft über ein Erbschaftsteuerabkommen mit Grossbritannien vom 23. Februar 1994

[110] AS 1995 3151 Bundesbeschluss (Genehmigung) vom 21. September 1994

[111] Austausch der Ratifikationsurkunden: 6. März 1995

### 4. Erbschaftsteuerabkommen von 1956

[112] BBl 1956 I 1567 Botschaft des Bundesrates an die Bundesversammlung über die Genehmigung des zwischen der Schweiz und Grossbritannien abgeschlossenen Abkommens zur Milderung der Doppelbesteuerung auf dem Gebiete der Erbschaftssteuern vom 14. Juli 1956

[113] AS 1957 181 Bundesbeschluss (Genehmigung) vom 13. Dezember 1956

[114] Austausch der Ratifikationsurkunden: 25. Februar 1957

### 5. Abkommen über Zusammenarbeit im Steuerbereich von 2011

[115] BBl 2012 4943 Botschaft zur Genehmigung der Abkommen mit Deutschland über die Zusammenarbeit im Steuer- und im Finanzmarktbereich und mit dem Vereinigten Königreich über die Zusammenarbeit im Steuerbereich sowie zum Bundesgesetz über die internationale Quellenbesteuerung vom 18. April 2012

[116] AS 2013 133 Bundesbeschluss über die Genehmigung des Abkommens zwischen der Schweiz und dem Vereinigten Königreich über die Zusammenarbeit im Steuerbereich und des Protokolls zur Änderung dieses Abkommens vom 15. Juni 2012

[117] Notenaustausch: 1. Januar 2013

## III. Verständigungsvereinbarungen

[118] BBL 2012 5285 Verständigungsvereinbarung zur Umsetzung von Artikel XVIII des am 20. März 2012 unterzeichneten Protokolls zur Änderung des am 6. Oktober 2011 in London unterzeichneten Abkommens zwischen der Schweizerischen Eidgenossenschaft und dem Vereinigten Königreich von Grossbritannien und Nordirland über die Zusammenarbeit im Steuerbereich

[119] Unterzeichnet: 18. April 2012

[120] Mutual agreement on the implementation of paragraph 5 of Article 24 of the Convention between the United Kingdom of Great Britain and Northern Ireland and the Swiss Confederation for the Avoidance of Double Taxation with Respect to Taxes on Income PDF 254.05 kB 23. Oktober 2023

[121] Verständigungsvereinbarung betreffend Einrichtungen der kollektiven Kapitalanlage PDF 12.12 kB 23. Oktober 2023

[122] Memorandum of unterstanding re. investment vehicles PDF 8.81 kB 23. Oktober 2023

[123] Verständigungsvereinbarung betreffend Vorsorgeeinrichtungen PDF 194.46 kB 23. Oktober 2023

[124] Memorandum of unterstanding re. pension schemes PDF 195.04 kB 23. Oktober 2023

## IV. Ausführungsvorschriften und Kreisschreiben

### 1. Zum Einkommensteuerabkommen von 1977

[125] SR 672.936.71 / AS 2009 831 Verordnung zum schweizerisch-britischen Doppelbesteuerungsabkommen vom 15. Oktober 2008

### 2. Zum Einkommensteuerabkommen von 1954/1974

[126] AS 1955 335 Bundesratsbeschluss über die Ausführung des Abkommens zwischen der Schweiz und Grossbritannien zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Steuern vom Einkommen vom 25. März 1955

[127] AS 1967 745 Änderung vom 25. April 1967

[128] BBI 1955 I 585 Kreisschreiben des Bundesrates an die Regierungen der Kantone betreffend das Abkommen mit Grossbritannien zur Vermeidung der Doppelbesteuerung auf dem Gebiete der Einkommenssteuern vom 25.März 1955 [Nur noch für die Ausdehnung des Abkommens von 1954 auf andere Gebiete von Bedeutung.]

## V. Vereinbarungen der Kantone

[129] AS a.F. 10, 1011 Vereinbarung zwischen dem Bundesrat der Schweizerischen Eidgenossenschaft, handelnd Namens des Kantons Waadt, und der Regierung Ihrer britischen Majestät betreffend den gegenseitigen Bezug von Erbschafts- und Vermächtnissteuern vom 28. August 1872

[130] n. publ. Notenwechsel zwischen dem im Namen des Kantons Waadt handelnden schweizerischen Botschafter in London und dem britischen Aussenminister über die Aufhebung der Vereinbarung vom 27. August 1872 betreffend den gegenseitigen Bezug von Erbschafts- und Vermächtnissteuern vom 24. Dezember 1957

[131] [Weitere Notenwechsel mit Australien (4./21. Mai 1959), Ceylon (8. April/19. Mai1959), Kanada (28. März/23. Juni 1958), Neuseeland (19./30. Dezember 1958)und Südafrika (15./17. Dezember 1958).]

## VI. Übersicht über die Auswirkungen des Abkommens

[132] Grossbritannien PDF 214.13 kB 7. April 2025

## VII. Formulare

### Antrag auf Rückerstattung der schweizerischen Verrechnungssteuer für Berechtigte mit Wohnsitz im Ausland

[133] 86 - Vereinigtes Königreich QDF 162.87 kB 7. September 2026

[134] 86a - Declaration of beneficial ownership (by fund manager) QDF 110.61 kB 18. September 2026

[135] 86b - Declaration of beneficial ownership (by intermediaries and nominees) QDF 102.22 kB 18. September 2026

### Antrag auf Rückerstattung der ausländischen Quellensteuer für Berechtigte mit Wohnsitz in der Schweiz

[136] Double Taxation Treaty Passport (DTTP) Scheme for overseas corporate lenders

[137] Applications and claims by non-residents under double taxation treaties

[138] R-GB 11 (860) - Antrag auf Befreiung von britischer Einkommenssteuer an der Quelle und Anforderung einer Rückerstattung britischer Einkommenssteuer

[139] R-GB 12 (861) - Antrag auf Befreiung von britischer Einkommenssteuer an der Quelle und Anforderung einer Rückerstattung britischer Einkommenssteuer

[140] R-GB 15 (864) - Anforderung auf Auszahlung einer britischen Steuergutschrift

[141] R-GB b Supplementary statement to the claim Form R-GB 12 PDF 29.06 kB 6. Oktober 2023

[142] R-GB c Certificat / Bescheinigung PDF 79.48 kB 6. Oktober 2023

[143] R43 - Tax repayment claim by a person not resident in the UK

[144] R 105 - Application for a saver not resident in the UK to get deposit account interest without tax taken off
