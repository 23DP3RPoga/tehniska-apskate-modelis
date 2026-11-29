# Tehnisko apskašu novērtējuma prognozēšana (CSDD 2024)

Mācību darbs "Pirmais modelis no nulles". Projekts nolasa CSDD 2024. gada tehnisko apskašu datus, sakārto tos un apmāca scikit-learn modeli, kas prognozē apskates novērtējumu (0–3) pēc ražotāja, izlaiduma gada, degvielas un apskates veida. Rezultāti un interpretācija ir failā rezultati.md.

## Struktūra
- `dati/` – neapstrādātais CSV tāds, kāds lejupielādēts, un `AVOTS.txt` (saite, datums, licence)
- `01_tirisana.py` – datu tīrīšana, saglabā `tirs.csv` (oriģinālu nemaina)
- `02_modelis.py` – modeļa apmācība un rezultāti
- `tirs.csv` – sakārtotie dati
- `rezultati.md` – rezultātu interpretācija

## Kā palaist
1. Uzstādi bibliotēkas:
   ```
   pip install pandas scikit-learn
   ```
2. Palaid skriptus pēc kārtas projekta mapē:
   ```
   python 01_tirisana.py
   python 02_modelis.py
   ```

## Bibliotēkas
- Python 3.10
- pandas
- scikit-learn

## Dati
CSDD, "Tehniskās apskates 2024. gadā", 2. daļa, data.gov.lv, licence CC0 1.0 Universal. Sīkāk `dati/AVOTS.txt`.