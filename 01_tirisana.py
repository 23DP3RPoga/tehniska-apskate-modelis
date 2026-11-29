from pathlib import Path
import pandas as pd

MAPE = Path(__file__).parent
SAKUMA_FAILS = MAPE / "dati" / "e341afa7-864a-49b2-82c0-ba97b671049a.csv"
TIRAIS_FAILS = MAPE / "tirs.csv"
NOSAUKUMI = ["id", "datums", "marka", "gads", "degviela", "veids", "rezultats"]
TEKSTA_KOLONNAS = ["marka", "degviela", "veids"]

izmestas = {}

# Failam nav galvenes rindas un tam sākumā ir BOM, tāpēc nosaukumus piešķiru pats, lasu ar utf-8-sig un visu kā tekstu, lai bojātā pirmā rinda nesajauc kolonnu tipus.
df = pd.read_csv(SAKUMA_FAILS, encoding="utf-8-sig", header=None, names=NOSAUKUMI, dtype=str)

# Saglabāju sākuma rindu skaitu, lai beigās varētu parādīt, cik rindu kopumā izmesta.
sakuma_rindas = len(df)

# Avotā latviešu burti ir dubultkodēti, tāpēc tekstu pārkodēju atpakaļ, citādi kategorijas būtu nepareizi uzrakstītas.
def labot(t):
    if not isinstance(t, str):
        return t
    try:
        return t.encode("latin-1").decode("cp1257")
    except (UnicodeEncodeError, UnicodeDecodeError):
        return t

for k in TEKSTA_KOLONNAS:
    df[k] = df[k].map(labot)

# Teksta lauki ir piepildīti ar atstarpēm līdz fiksētam garumam, tāpēc tās noņemu, citādi "Benzīns" un "Benzīns   " būtu dažādas kategorijas.
for k in TEKSTA_KOLONNAS:
    df[k] = df[k].str.strip()

# Tukša degviela pēc atstarpju noņemšanas ir tukša virkne, ko pārvēršu par trūkstošu vērtību.
df["degviela"] = df["degviela"].replace("", pd.NA)

# Pirmajā rindā id vietā ir teksts "_id", tāpēc rindas ar nenolasāmu id izmetu.
df["id"] = pd.to_numeric(df["id"], errors="coerce")
maska = df["id"].isna()
izmestas["nenolasāms id"] = int(maska.sum())
df = df[~maska]

# Katrai apskatei ir savs id, tāpēc atkārtots id nozīmētu dublētu ierakstu, un tādus izmetu.
maska = df.duplicated(subset=["id"])
izmestas["dublikāti pēc id"] = int(maska.sum())
df = df[~maska]

# Gads un novērtējums pēc lasīšanas kā teksts ir virknes, tāpēc tos pārvēršu par skaitļiem; nepārvēršamais kļūst par NaN.
df["gads"] = pd.to_numeric(df["gads"], errors="coerce")
df["rezultats"] = pd.to_numeric(df["rezultats"], errors="coerce")

# Rindas bez gada vai novērtējuma modelim nederēs, tāpēc tās izmetu.
maska = df["gads"].isna() | df["rezultats"].isna()
izmestas["trūkst gads vai novērtējums"] = int(maska.sum())
df = df[~maska]

# Izlaiduma gads ārpus 1900-2024 nav ticams 2024. gada apskašu failā, tāpēc šādas rindas izmetu.
maska = (df["gads"] < 1900) | (df["gads"] > 2024)
izmestas["neticams gads"] = int(maska.sum())
df = df[~maska]

# Tukšā degviela ir gandrīz tikai piekabēm un puspiekabēm bez dzinēja, tāpēc to neizmetu, bet marķēju ar atsevišķu kategoriju.
tuksa_degviela = int(df["degviela"].isna().sum())
df["degviela"] = df["degviela"].fillna("Nav (piekabe)")

# Marka satur arī modeli, tāpēc paturu pirmo vārdu kā ražotāju.
df["razotajs"] = df["marka"].str.split().str[0]

# Id un datums modelim nav vajadzīgi , tāpēc tīrajā failā atstāju tikai noderīgās kolonnas.
df = df[["razotajs", "gads", "degviela", "veids", "rezultats"]].copy()
df["gads"] = df["gads"].astype(int)
df["rezultats"] = df["rezultats"].astype(int)

# Saglabāju tīros datus jaunā failā tirs.csv, nemainot oriģinālo CSV.
df.to_csv(TIRAIS_FAILS, index=False, encoding="utf-8")

print("Rindas sākumā:", sakuma_rindas)
for iemesls, skaits in izmestas.items():
    print(f"Izmestas ({iemesls}): {skaits}")
print("Degviela tukša, aizpildīta ar 'Nav (piekabe)':", tuksa_degviela)
print("Rindas beigās:", len(df))