import sys; sys.path.insert(0, '/tmp/claude-0/s/731405281177/scratchpad')
from ed import *
F = 'concepts/financial-order-of-operations.md'
sub(F, "Tilbury's fund is three to six months in 2023, three to five in 2024, five in 2025 and five or \"typically\" three to six in 2026. Shah's is three to six months in 2025, three, six or nine in July 2026, and one, three and then six in October 2026 ("+SO+", 14:42). Her debt line is 8% in 2025, missing in July 2026 and 8% again in October 2026 ("+SO+", 14:12). Neither mentions the change.",
 "Shah's fund is three to six months in 2025, three, six or nine in July 2026, and one, three and then six in October 2026 ("+SO+", 14:42). Her debt line is 8% in 2025, missing in July 2026 and 8% again in October 2026 ("+SO+", 14:12). Tilbury's fund is three to six months in 2023, three to five in 2024, five in 2025 and five or \"typically\" three to six in 2026. Neither mentions the change.")
A = 'sources/nischa-financial-literacy-54-minutes.md'
sub(A, '- **Captions.** Shop names and rule names are garbled ("Waitro", "an Audi or a little shop", "503020", "2410"), and one sentence on US property tax does not parse (47:13).',
 '- **Captions.** One sentence on US property tax does not parse (47:13). Shop names and rule names are garbled: "Waitro", "an Audi or a little shop", "503020", "2410".')
Yp = 'sources/yang-stock-market-for-beginners.md'
sub(Yp, '- **Three figures look wrong as captioned.** 0.1% of $1 million is $1,000, not $100 (this page\'s arithmetic). "425x" for the market since 2000 is most likely 4.25 times. And 1,400 to 6,000 is over four times, where he says "nearly three times" (09:15). Each may be a caption error.',
 '- **Three figures look wrong as captioned.** 0.1% of $1 million is $1,000, not $100 (this page\'s arithmetic). The market\'s rise since 2000 is given as "425x" (20:00), most likely 4.25 times. And he says "nearly three times" for a rise from 1,400 to 6,000, which is over four times (09:15). Each may be a caption error.')
finish()
