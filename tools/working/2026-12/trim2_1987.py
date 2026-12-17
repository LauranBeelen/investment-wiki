import pathlib, sys
p = pathlib.Path(sys.argv[1])
t = p.read_text(encoding="utf-8")
def rep(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:60])
    t = t.replace(old, new)

rep("- In managers he wants competence and honesty (para. 95). He says many chief executives lack skill at allocating capital, though one who retains earnings equal to 10% of net worth a year has deployed more than 60% of the company's capital after ten years (para. 106).",
    "- In managers he wants competence and honesty (para. 95), and he says many chief executives lack skill at allocating capital (para. 106).")
rep(" The best returns, in his experience, come from companies doing much the same as five or ten years earlier (para. 23).", "")
rep("- What he asks of a business offered to Berkshire: at least $10 million of after-tax earnings, consistent earning power, good returns on equity with little or no debt, management in place, simplicity and a stated price (paras. 159–164).",
    "- What he asks of a business offered to Berkshire: consistent earning power, good returns on equity with little or no debt, management in place, simplicity and a stated price (paras. 160–164).")
rep("The section on marketable securities is the part the wiki needs. He buys", "He buys")
rep("He believes it has averaged at least 25% a year before tax over decades, has never calculated it exactly, and says one or two bad cases could change the figure",
    "He believes it has averaged at least 25% a year before tax over decades, without an exact calculation, and says one or two bad cases could change the figure")
rep("Over the 23 years since present management took over, book value", "Over 23 years book value")
rep("As listed in the letter for 1987; the table carries no date of its own (para. 99).", "From the letter's table, which carries no date (para. 99).")
rep("He says it took him 20 years of looking for bargains to see this (para. 101).", "It took him 20 years of looking for bargains to see this, he says (para. 101).")
rep("- He sets the image against a profession in which", "- Against it he sets a profession in which")
rep("- In the October break a few stocks reached prices that interested Berkshire and rebounded before it could buy in size (para. 124).",
    "- In the October break a few stocks fell to prices that interested Berkshire, and rebounded before it could buy much (para. 124).")
rep("- A long suspension of trading would not bother them (para. 86).\n", "")
rep("with no time or price for sale in mind (para. 85).", "with no time or price for sale in mind (para. 85). A long suspension of trading would not bother them (para. 86).")
p.write_text(t, encoding="utf-8")
