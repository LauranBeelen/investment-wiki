import sys; sys.path.insert(0, '/home/user/investment-wiki/tools/working/2026-12/research-2026-12-25')
from rs import *
ids = '''sharpe-adaptive-asset-allocation-policies-2010 10YHp5qKr3-LHJUP2gkNEb1CARh-rOf46
scott-sharpe-watson-4-percent-rule-2008 15_zFph6SwwVu-ZDNd2brCS92n168GELb
barber-odean-all-that-glitters-2008 1XeLTNOCpX_jXZPjc6c5ImhyjU9jvZB1X
barber-odean-boys-will-be-boys-2001 1fJ-Zdaey4kLnFDdLBNFhsFoKsRs6tno3
hendershott-jones-menkveld-algorithmic-trading-2011 1rvDkH4jrsaFqAGHIw2rryqJVacrNrEtk
brogaard-hendershott-riordan-hft-price-discovery-2014 18WHXH8BbUjugmUJ9kmn0Dq4REeOnQRDy
hendershott-hidden-costs-of-changing-indices 14BpHrGAwn3ChZ7won7U7sriibNITQREm
thaler-nobel-lecture-2017 1jKct6qO6huaJAWqI_UKyfmvy7VYNDvKF
granger-nobel-lecture-2003 1MPAk-MLSY8o9PqIo82sjL4B77CXMGQlG
nobel-2003-time-series-background 1Nm5wwbi0EqCvZ7PXtbsZf4VxFQ0Y5ElH
nobel-2022-financial-intermediation-background 1VOue--g6GgX8Z0a7Zb7q3cpWjm4OZonE
bernanke-nobel-lecture-2022 1s77sgXu6TDqwyw80x_02xHOx71mobPjx
diamond-nobel-lecture-2022 19Nz4D9B19PUIxL22Uyt9p_7b-eq5EZ8F
berkshire-letter-2012 12_XXthNmtpKF89GP5BZB3ExOy8DeedkB
berkshire-letter-2018 1gFJasAkFQb4Op82HedbB5iUsuly-VuYk
berkshire-letter-2024 1d5EOpweMMdKKJ1MhvJtQe9HTRZARBze7'''
for l in ids.split('\n'):
    a,b=l.split(); drive(a,b)
finish()
