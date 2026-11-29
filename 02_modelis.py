from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.dummy import DummyClassifier
from sklearn.preprocessing import OrdinalEncoder
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

MAPE = Path(__file__).parent
df = pd.read_csv(MAPE / "tirs.csv")

# Mērķis ir apskates novērtējums (0-3), pazīmes ir pārējās četras kolonnas.
PAZIMES = ["razotajs", "gads", "degviela", "veids"]
X = df[PAZIMES].copy()
y = df["rezultats"]

# Modelis nesaprot tekstu, tāpēc teksta kolonnas pārvēršu skaitļos; nezināmas vērtības testā kļūst par -1.
teksta = ["razotajs", "degviela", "veids"]
kodetajs = OrdinalEncoder(handle_unknown="use_encoded_value", unknown_value=-1)

# Sadalu datus 80% treniņam un 20% testam; stratify nodrošina vienādu klašu proporciju abās daļās.
X_tren, X_tests, y_tren, y_tests = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Kodētāju mācu tikai uz treniņa datiem, lai testa dati "neiesūcas" modelī.
X_tren[teksta] = kodetajs.fit_transform(X_tren[teksta])
X_tests[teksta] = kodetajs.transform(X_tests[teksta])

# Bāzes līnija vienmēr nosauc treniņa datu biežāko atbildi.
baze = DummyClassifier(strategy="most_frequent")
baze.fit(X_tren, y_tren)
baze_prec = accuracy_score(y_tests, baze.predict(X_tests))

# Random Forest ir viens scikit-learn modelis, kas dod arī pazīmju svarīgumu; min_samples_leaf ierobežo pārmērīgu pielāgošanos.
modelis = RandomForestClassifier(
    n_estimators=100, min_samples_leaf=20, random_state=42, n_jobs=-1
)
modelis.fit(X_tren, y_tren)
prognoze = modelis.predict(X_tests)
modela_prec = accuracy_score(y_tests, prognoze)

# Abi skaitļi blakus  modelis pret bāzes līniju.
print(f"Modeļa precizitāte testā:  {modela_prec:.4f}")
print(f"Bāzes līnija (biežākā):    {baze_prec:.4f}")
print(f"Starpība:                  {modela_prec - baze_prec:+.4f}")

# Svarīgākās kolonnas pēc modeļa aprēķinātā svarīguma.
svarigums = pd.Series(modelis.feature_importances_, index=PAZIMES).sort_values(ascending=False)
print("\nPazīmju svarīgums:")
print(svarigums.round(4))
print("\nDivas svarīgākās kolonnas:", list(svarigums.index[:2]))

# Parādu dažas kļūdainas testa rindas, lai rezultati.md varētu izvēlēties vienu piemēru.
kludas = X_tests.copy()
kludas[teksta] = kodetajs.inverse_transform(kludas[teksta])
kludas["pareizi"] = y_tests
kludas["prognoze"] = prognoze
print("\nPiemēri, kur modelis kļūdās:")
print(kludas[kludas["pareizi"] != kludas["prognoze"]].head(5))

# Kļūdu matrica parāda, kuras klases modelis jauc, un vai tas kādreiz prognozē retāko klasi 3.
print("\nKļūdu matrica (rindas = pareizi, kolonnas = prognoze):")
print(confusion_matrix(y_tests, prognoze))
print(classification_report(y_tests, prognoze, digits=3, zero_division=0))