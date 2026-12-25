import sys; sys.path.insert(0, '/home/user/investment-wiki/tools/working/2026-12/research-2026-12-25')
from rs import *
after('entities/s-and-p-500.md', '| 2023 and 2024 |', '| 2025, and 1965 to 2025 | Up 17.9% in 2025 with dividends; 10.5% a year over 1965 to 2025 | Performance table in Berkshire\'s annual report for 2025 | '+T('berkshire-annual-report-2025','Berkshire annual report 2025')+', p. 24 |')
after('index.md', '- [[volatility]]:', '- [[value-at-risk]]: One number for how much a set of positions could lose at a stated probability: how a bank computes it, what it depends on, and what one lecture leaves out.')
after('index.md', '- [[rebalancing]]:', '- [[risk-parity]]: Weighting asset classes by risk instead of by money, with borrowing to restore the return. One lecture, no data.')
after('index.md', '- [[yield-curve-spread]]:', '- [[house-price-to-rent-ratio]]: House prices against rents, as three central bank letters use it. US readings to 2012 and one for Norway; not tracked, nothing Swiss.')
finish()
