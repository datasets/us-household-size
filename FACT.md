# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
r={x['year']:x for x in csv.DictReader(open('data/us-household-size.csv'))}
for y in ('1940','1960','1990','2026'):
    x=r[y]; big=sum(int(x[k+'_person_households_thousands']) for k in ('five','six','seven_plus')) if x['five_person_households_thousands'] else None
    print(y,x['households_thousands'],x['people_per_household'],x['under_18_per_household'],x['adults_per_household'],x['one_person_households_thousands'],x['one_person_share_pct'],big and round(100*big/int(x['households_thousands']),1))
print(min(r.values(),key=lambda x:float(x['people_per_household']))['year'])
PY
```

Expected: 1940 3.67 (1.14 under 18, 2.53 adults); 1960 3.33, 1.21, 2.12, one-person 6,917 thousand = 13.1%, 5+ = 22.6%; 1990 2.63; 2026 137,100 thousand households, 2.47 (lowest on record), 0.53, 1.94, one-person 40,500 thousand = 29.5%, 5+ = 8.5%. Revised duplicates kept for 1993, 2011, 2021.
