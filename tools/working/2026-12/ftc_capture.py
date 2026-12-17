#!/usr/bin/env python3
"""Build raw/filings/ftc-v-warrior-trading-2022-raw.md from the pdftotext output
of the complaint and the order, plus the text of the agency's web pages.

Usage: python3 -I ftc_capture.py <ftc-dir> <out-file>
"""
import html
import pathlib
import re
import sys

src = pathlib.Path(sys.argv[1])
out_path = pathlib.Path(sys.argv[2])

BULLET = ""


def join(a: str, b: str) -> str:
    if re.search(r"[A-Za-z0-9][-–]$", a):
        return a + b
    return a + " " + b


# ---------------------------------------------------------------- complaint
C_HEAD = re.compile(r"^\s*Case 3:22-cv-30048 Document 1 Filed 04/19/22 Page \d+ of 29\s*$")
C_PAGENO = re.compile(r"^\s{20,}\d{1,2}\s*$")
MAIN_HEADINGS = {
    "SUMMARY OF CASE", "JURISDICTION AND VENUE", "PLAINTIFF", "DEFENDANTS", "COMMON ENTERPRISE",
    "COMMERCE", "DEFENDANTS’ BUSINESS ACTIVITIES", "VIOLATIONS OF THE FTC ACT",
    "VIOLATIONS OF THE TELEMARKETING SALES RULE",
}
SUB_HEADINGS = {
    "Day-Trading Is Extremely Risky", "Especially for Inexperienced Traders with Limited Resources",
    "Warrior Trading’s Marketing Campaign and Sales Process", "Warrior Trading’s Offers",
    "Warrior Trading’s Deceptive Telemarketing",
    "Warrior Trading’s Earnings Claims Are False or Unsubstantiated",
    "Count I — False or Unsubstantiated Earnings Claims", "Count II — Other Misrepresentations",
    "Regarding Warrior Trading’s Goods and Services", "Count III – TSR Violations",
}


def complaint() -> tuple[list[str], int]:
    lines = (src / "complaint" / "complaint.txt").read_text(encoding="utf-8").split("\n")
    start = next(i for i, l in enumerate(lines) if "for its Complaint alleges:" in l)
    end = next(i for i, l in enumerate(lines) if "Document 1 Filed 04/19/22 Page 28 of 29" in l)
    body = []
    for l in lines[start:end]:
        if C_HEAD.match(l) or C_PAGENO.match(l):
            body.append("")
        else:
            body.append(l.rstrip())
    runs, cur = [], []
    for l in body + [""]:
        if l.strip():
            cur.append(l)
        elif cur:
            runs.append(cur)
            cur = []

    blocks: list[list] = []  # [kind, text]
    expected = 1
    for run in runs:
        if len(run) >= 2:
            qlines = []
            for l in run:
                s = l.strip()
                if s.startswith(BULLET):
                    s = "- " + s[1:].strip()
                qlines.append("> " + s)
            blocks.append(["quote", "\n".join(qlines)])
            continue
        l = run[0]
        s = l.strip()
        indent = len(l) - len(l.lstrip())
        m = re.match(r"^\s+(\d{1,3})\.\s+(\S.*)$", l)
        if s in MAIN_HEADINGS:
            blocks.append(["heading", "## " + s])
        elif s in SUB_HEADINGS:
            if blocks and blocks[-1][0] == "subheading":
                blocks[-1][1] += " " + s
            else:
                blocks.append(["subheading", "### " + s])
        elif re.fullmatch(r"Fig\. ?\d\.?", s):
            blocks.append(["fig", s + " [screenshot, not captured]"])
        elif m and int(m.group(1)) == expected:
            blocks.append(["para", f"[{expected}] " + m.group(2).strip()])
            expected += 1
        elif s.startswith(BULLET):
            blocks.append(["quote", "> - " + s[1:].strip()])
        elif indent >= 12 and re.match(r"^[a-c]\.\s+\S", s):
            blocks.append(["sub", re.sub(r"^([a-c]\.)\s+", r"\1 ", s)])
        elif indent >= 12:
            if blocks and blocks[-1][0] == "sub":
                blocks[-1][1] = join(blocks[-1][1], s)
            else:
                blocks.append(["quote", "> " + s])
        else:
            if blocks and blocks[-1][0] in ("para", "tail"):
                blocks[-1][1] = join(blocks[-1][1], s)
            else:
                blocks.append(["tail", s])
    return [b[1] for b in blocks], expected - 1


PAGE_28 = """[105] Defendants’ acts and practices, as described in Paragraph 103, also violate the TSR prohibition on misrepresenting any material aspect of the performance, efficacy, nature, or central characteristics of goods or services that are the subject of a sales offer, 16 C.F.R. § 310.3(a)(2)(iii).

[106] Defendants’ acts and practices, as described in Paragraph 103, also violate the TSR prohibition on making a false or misleading statement to induce any person to pay for goods or services, 16 C.F.R. § 310.3(a)(4).

## CONSUMER INJURY

[107] Consumers are suffering, have suffered, and will continue to suffer substantial injury as a result of Defendants’ violations of the FTC Act and the TSR. Absent injunctive relief by this Court, Defendants are likely to continue to injure consumers and harm the public interest.

## PRAYER FOR RELIEF

Wherefore, Plaintiff requests that the Court:

A. Enter a permanent injunction to prevent future violations of the FTC Act and the TSR by Defendants;

B. Grant preliminary injunctive and ancillary relief;

C. Award monetary and other relief as provided by law; and

D. Award any other and additional relief as the Court determines to be just and proper.

Respectfully submitted,

Dated: 4/19/2022 [handwritten]. Signed for the plaintiff above the name of Roberto Anguizola, with Benjamin R. Davidson and Suzanne Barth, Federal Trade Commission, attorneys for the plaintiff. [Capture note: signature block summarised; telephone numbers and bar numbers left out.]"""


# -------------------------------------------------------------------- order
O_HEAD = re.compile(r"^\s*Case 3:22-cv-30048-MGM Document 6 Filed 05/25/22 Page \d+ of 36\s*$")
O_FOOT = re.compile(r"^\s*Page\s+\d+\s+of\s*\d+\s*$")
O_ITEM = re.compile(r"^\s*(\d{1,2}|[A-I])\.\s{2,}(\S.*)$")
O_SECTION = re.compile(r"^[IVX]+\.\s+[A-Z][A-Z ,]+$")
O_STARTS = ("IT IS ORDERED", "IT IS FURTHER ORDERED", "THEREFORE, IT IS ORDERED",
            "For the purpose of this Order", "SO ORDERED")


def order() -> list[str]:
    lines = (src / "order" / "order.txt").read_text(encoding="utf-8").split("\n")
    start = next(i for i, l in enumerate(lines) if "filed its" in l and "Plaintiff, the Federal Trade Commission" in l)
    end = next(i for i, l in enumerate(lines) if "UNITED STATES DISTRICT JUDGE" in l) + 1
    blocks: list[str] = []
    for l in lines[start:end]:
        if not l.strip() or O_HEAD.match(l) or O_FOOT.match(l):
            continue
        s = re.sub(r"\s+", " ", l.strip())
        m = O_ITEM.match(l)
        if s in ("FINDINGS", "DEFINITIONS", "ORDER") or O_SECTION.match(s):
            blocks.append("## " + s)
        elif m:
            blocks.append(f"{m.group(1)}. " + re.sub(r"\s+", " ", m.group(2).strip()))
        elif s.startswith(O_STARTS) or s == "UNITED STATES DISTRICT JUDGE" or not blocks or blocks[-1].startswith("## "):
            blocks.append(s)
        else:
            blocks[-1] = join(blocks[-1], s)
    return blocks


# ---------------------------------------------------------------- web pages
def page_lines(name: str) -> list[str]:
    t = (src / name).read_text(encoding="utf-8", errors="replace")
    t = re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", t)
    m = re.search(r"(?is)<main[^>]*>(.*?)</main>", t)
    body = m.group(1) if m else t
    body = re.sub(r"(?i)<(br|/p|/div|/li|/h\d|/tr)[^>]*>", "\n", body)
    body = re.sub(r"<[^>]+>", " ", body)
    body = html.unescape(body)
    lines = [re.sub(r"\s+", " ", l).strip() for l in body.split("\n")]
    lines = [re.sub(r"\s+([.,;:])", r"\1", l) for l in lines if l]
    return lines


def between(lines: list[str], first_prefix: str, stop_prefix: str) -> list[str]:
    i = next(k for k, l in enumerate(lines) if l.startswith(first_prefix))
    j = next(k for k, l in enumerate(lines) if k > i and l.startswith(stop_prefix))
    return lines[i:j]


def status_entry() -> list[str]:
    lines = (src / "status" / "status.txt").read_text(encoding="utf-8").split("\n")
    i = next(k for k, l in enumerate(lines) if l.startswith("FTC v. WARRIOR TRADING"))
    j = next(k for k, l in enumerate(lines) if k > i and l.startswith("FTC v. "))
    return [l.rstrip() for l in lines[i:j] if l.strip()]


c_blocks, last_para = complaint()
assert last_para == 104, last_para
o_blocks = order()
press = between(page_lines("press/press.html"), "The Federal Trade Commission is cracking down", "The Federal Trade Commission works to")
refund = between(page_lines("refund-release/release.html"), "The Federal Trade Commission is sending payments", "The Federal Trade Commission works to")
refunds_page = between(page_lines("refunds-page/refunds.html"), "November 2024", "Consumer Information")
case_page = between(page_lines("case/case.html"), "Last Updated", "Related Refunds")
status = status_entry()

HEADER = """# Raw capture: FTC v. Warrior Trading, Inc. (2022): complaint, stipulated order and the agency's announcements

- Case: Federal Trade Commission v. Warrior Trading, Inc., Warrior Operating Inc. (also d/b/a Warrior Trading) and Ross Cameron, United States District Court for the District of Massachusetts, Western Division, No. 3:22-cv-30048 (docketed as 3:22-cv-30048-MGM)
- Publisher: US Federal Trade Commission (www.ftc.gov), FTC matter number 2023198
- Case page: https://www.ftc.gov/legal-library/browse/cases-proceedings/2023198-warrior-trading-inc-ftc-v
- Part A, complaint (court document 1, filed 2022-04-19, 29 pages): https://www.ftc.gov/system/files/ftc_gov/pdf/2023198WarriorTradingComplaint_0.pdf (Drive file id 1OkU131mhJSmq2G9o_joaKxAVniRVz9hx)
- Part B, stipulated order (court document 6, filed 2022-05-25, 36 pages; the FTC's case page calls it "Final Order" and dates it 2022-05-26): https://www.ftc.gov/system/files/ftc_gov/pdf/Warrior%20Trading%20Final%20Order.pdf (Drive file id 1oATaszWwUnPxmIlBKmirOvQKdogO90wz)
- Part C, agency pages: press release of 2022-04-19, press release of 2023-01-10, refund page (entry dated November 2024), case page (last updated 2023-01-10) and the case's entry in the FTC's litigation status report of 2022-06-30. Addresses are given with each.
- Retrieved: 2026-12-08
- Method: the PDFs were downloaded from www.ftc.gov and their text taken with `pdftotext -layout`. Page headers, page numbers and the blank lines of double spacing were removed and the lines of each paragraph joined. Web pages: text of the page's main element.
- Reading aid, Part A: the number in square brackets at the start of a paragraph is the complaint's own paragraph number (written "1." in the original). Passages the complaint sets as indented quotations are shown as block quotes with their original line breaks. Headings are not numbered.
- Part A, page 28: that page has no text layer. Paragraphs 105 to 107 and the prayer for relief were typed from the page image.
- Part B: the published PDF is a scan with machine-read text, so small reading errors are possible. Its own numbering ("1.", "A.", "I.") is kept as printed and no numbers were added.
- Not captured: the complaint's five figures (screenshots of advertisements, of the sign-up page and of a slide), which are marked where they stood; its civil cover sheet and three summonses; the signature blocks, which are summarised in capture notes; Attachment A to the order (pages 21 to 36, a reprint of the Telemarketing Sales Rule, 16 CFR Part 310); the motion asking the court to enter the order (court document 2, three pages), which is summarised in a capture note.

Everything below this line is the extracted text, unedited apart from what is listed above. Capture notes are in square brackets and begin "Capture note".

---

# Part A. Complaint for Permanent Injunction, Monetary Relief, and Other Relief

[Capture note: caption. United States District Court for the District of Massachusetts, Western Division. Federal Trade Commission, Plaintiff, v. Warrior Trading, Inc., a corporation, Warrior Operating Inc., a corporation, also d/b/a Warrior Trading, and Ross Cameron, individually and as an officer of Warrior Trading, Inc., and Warrior Operating Inc., Defendants. Case No. 3:22-cv-30048. Document 1, filed 04/19/22.]
"""

ORDER_INTRO = """---

# Part B. Stipulated Order for Permanent Injunction, Monetary Judgment, and Other Relief

[Capture note: caption as in Part A. Case 3:22-cv-30048-MGM, document 6, filed 05/25/22, 36 pages, of which the order is pages 1 to 20.]
"""

ORDER_END = """[Capture note: in the copy the FTC publishes, the day and month after "SO ORDERED" and the judge's signature line (page 18) are blank. The court's filing stamp on every page reads "Document 6 Filed 05/25/22". Pages 19 and 20, "SO STIPULATED AND AGREED": for the plaintiff, the names of Roberto Anguizola, Benjamin R. Davidson and Suzanne Barth, Federal Trade Commission; for the defendants, Nicolas Morgan, Paul Hastings LLP, attorney for Warrior Trading, Inc., Warrior Operating, Inc., and Ross P. Cameron, dated 3/31/22; and the signatures of Ross P. Cameron, individually and as an officer of both companies, and of each company by its president, Ross P. Cameron, with a handwritten date that the scan renders illegibly. Pages 21 to 36, Attachment A, reprint 16 CFR Part 310 and are not captured.]

[Capture note: the motion (document 2, filed 04/19/22). The FTC "respectfully asks the Court to enter the attached proposed Stipulated Order for Permanent Injunction, Monetary Judgment, and Other Relief". It says: "Plaintiff and Defendants have agreed to the terms of the proposed Stipulated Final Order, as evidenced by their signatures thereon. Defendants further consent to the filing of this Motion." Address: https://www.ftc.gov/system/files/ftc_gov/pdf/2023198WarriorTradingMotionPermInjunction_0.pdf]
"""

parts = [HEADER.rstrip("\n")]
parts += c_blocks
parts.append("[Capture note: page 28 follows, typed from the page image.]")
parts.append(PAGE_28)
parts.append("[Capture note: not captured after this point: the civil cover sheet, which names Nicolas Morgan, Paul Hastings LLP, as the defendants' attorney, and three summonses addressed to the defendants in his care.]")
parts.append(ORDER_INTRO.rstrip("\n"))
parts += o_blocks
parts.append(ORDER_END.rstrip("\n"))
parts.append("---\n\n# Part C. The agency's pages")
parts.append("## Press release, 2022-04-19: \"Federal Trade Commission Cracks Down on Warrior Trading For Misleading Consumers With False Investment Promises\"\n\nAddress: https://www.ftc.gov/news-events/news/press-releases/2022/04/federal-trade-commission-cracks-down-warrior-trading-misleading-consumers-false-investment-promises")
parts += press
parts.append("## Press release, 2023-01-10: \"FTC Returns More Than $2.9 Million To Consumers Harmed by Warrior Trading\"\n\nAddress: https://www.ftc.gov/news-events/news/press-releases/2023/01/ftc-returns-more-29-million-consumers-harmed-warrior-trading")
parts += refund
parts.append("## Refund page: \"Warrior Trading Refunds\"\n\nAddress: https://www.ftc.gov/enforcement/refunds/warrior-trading-refunds")
parts += refunds_page
parts.append("## Case page, as retrieved\n\nAddress: https://www.ftc.gov/legal-library/browse/cases-proceedings/2023198-warrior-trading-inc-ftc-v")
parts += case_page
parts.append("## Entry in the FTC's \"Semiannual Litigation Status Report - June 30, 2022\"\n\nAddress: https://www.ftc.gov/system/files/ftc_gov/pdf/litigation-status-june-2022.pdf")
parts.append("```\n" + "\n".join(status) + "\n```")

text = "\n\n".join(parts) + "\n"
out_path.parent.mkdir(parents=True, exist_ok=True)
out_path.write_text(text, encoding="utf-8")
nums = [int(n) for n in re.findall(r"^\[(\d+)\] ", text, re.M)]
assert nums == list(range(1, 108)), nums
print(f"wrote {out_path}: {len(text.split())} words, paragraphs 1 to {nums[-1]}, {len(o_blocks)} order blocks")
