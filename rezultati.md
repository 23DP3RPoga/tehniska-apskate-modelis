# Rezultāti

## 1. Kas ir šie dati un no kurienes tie nāk?
CSDD 2024. gadā veiktās tehniskās apskates, "Tehniskās apskates 2024. gadā" datu kopas otrā daļa. Fails satur 236251 rindas ar ierakstiem tajās fiksēti apskates datumi, transportlīdzekļu markas un modeļi, izlaiduma gadi, degvielas veidi, apskašu veidi (pamatpārbaude, atkārtota, pēc ceļa pārbaudes) un novērtējums.Novērtējums ir tehniskā stāvokļa vērtējums  0 = trūkumu nav, 1 = sīks trūkums, 2 = būtisks trūkums, 3 = bīstams trūkums. Dati ņemti no Latvijas atvērto datu portāla data.gov.lv: CSDD datu kopa "Tehniskās apskates 2024. gadā", 2. daļa. Pilns avots (saite, datums, licence) ir failā `dati/AVOTS.txt`.

## 2. Kas ar datiem bija nepareizi un ko es izdarīju?
**Nebija galvenes rindas**
- Pirmā rinda bija datu ieraksts, kuram sākumā bija _id .
- Kolonnu nosaukumus piešķīru pats.
- Izmetu vienu rindu ar nenolasāmu id.

**Sabojāti latviešu burti**
- Piemēram, Benzīns vietā bija Benzîns ,ŠKODA vietā bija ÐKODA .
- Teksts avotā ir dubultkodēts, tāpēc pārkodēju to atpakaļ.

**Teksta lauki piepildīti ar atstarpēm**
- Lauki bija piepildīti ar atstarpēm līdz fiksētam garumam.
- Noņēmu tās citādi viena kategorija sadalītos vairākās.

**Tukša degviela 18919 rindās**
- Pārbaudīju 40 nejaušos ierakstos visi bija piekabes vai puspiekabes, un 30 biežākie ražotāji šajās rindās ir piekabju ražotāji (SCHMITZ, KRONE, TIKI u.c.).
- Piekabei nav dzinēja, tāpēc šī vērtība nav zudusi, bet nepastāv.
- Rindas neizmetu, bet marķēju ar kategoriju "Nav (piekabe)".
- Ierobežojums tāds ka pārbaudīju paraugu, nevis katru rindu, tāpēc droši varu teikt tikai "gandrīz visas".

**Izmestās rindas pa iemesliem**
- Nenolasāms id: 1
- Dublikāti pēc id: 0
- Trūkst gads vai novērtējums: 0
- Neticams gads: 0

**Datuma kolonna**
- Modelī netika izmantota, jo tā nav vajadzīga prognozei.

**Ražotājs**
- Iegūts kā markas pirmais vārds.
- Parveidoju LAND ROVER kļūstot par LAND.

## 3. Ko modelis prognozē un cik labi?
Modelis Random Forest prognozē apskates novērtējumu (0, 1, 2 vai 3) pēc ražotāja, izlaiduma gada, degvielas un apskates veida. Datus sadalīju 80% treniņam un 20% testam.

| | Precizitāte testā |
|---|---|
| Modelis | **61,9%** |
| Bāzes līnija| **40,8%** |
| Starpība | **+21,1 procentpunkti** |

Starpība ir ievērojama testā ir 47 250 rindu, un modelis pārspēj bāzes līniju par ~21 procentpunktu. Tomēr aptuveni 38% prognožu ir nepareizas. Turklāt modelis nekad neprognozē vērtējumu 3 no 348 šādiem gadījumiem testā tas neatpazina nevienu 34 gadijumus nosauca par 0, 32 gadijumus par 1, 282 gadijumus par 2. Biežākā jaukšana ir 1 sajaucot ar 2, 6666 gadījumos pareizais 1 tika nosaukts par 2.

## 4. Kuras divas kolonnas bija svarīgākās un vai tas ir loģiski?
Svarīgākās ir gads 0,49 un veids 0,33 ,razotajs 0,11 ,degviela 0,07.

- gads ir loģisks: vērtējumu 0 saņem ~10% 1990.–2009. gada auto, bet ~81% 2020. gada auto. Sakarība nav vienkārši "vecāks = sliktāks", jo 1950.–1960. gada auto ir ļoti maz un tās ir retas.
- veids ir loģisks, jo atkārtota pārbaude notiek tikai pēc vērtējuma "2" pamatpārbaudē, atkārtotajām apskatēm 70,5% ir vērtējums 1, bet pamatpārbaudēm 41,2% ir vērtējums 2. Tomēr tā ir procesa sekas, nevis auto īpašība, tāpēc modelis daļēji "zina" iepriekšējo apskates iznākumu.
- degviela svarīgumu daļēji skaidro piekabes no tām 52% gadījumu ir vērtējums 0, bet dīzeļauto tikai 20%. 

## 5. Konkrēta rinda, kurā modelis kļūdās
VOLVO, 2009. gads, dīzeļdegviela, atkārtota apskate: pareizais vērtējums bija **0**, modelis prognozēja **1**.
Tīrajos datos šādu ierakstu ir 397, un to vērtējumi sadalās: 250 ar vērtējumu 1 (63,0%), 99 ar 0 (24,9%) un 48 ar 2 (12,1%). Modelis katrai šādai kombinācijai nosauc biežāko vērtējumu, tāpēc tas izvēlējās 1. Šis auto piederēja mazākajai daļai (~25%), kam bija 0. Modelis neredz nobraukumu, apkopi un reālo stāvokli, tāpēc divus vienādi aprakstītus auto atšķirt nevar.

## 6. Ko ar šo modeli NEDRĪKST darīt?
To nedrīkst izmantot, lai spriestu par konkrēta auto drošību vai lai prognozētu, vai auto saņems vērtējumu "3" ,jo no 348 bīstamajiem gadījumiem testā modelis neatpazina nevienu, un tas redz tikai gadu, ražotāju, degvielu un apskates veidu, nevis auto reālo stāvokli.

## Pašvērtējums

Izdevās izveidot pilnu ķēdi no neapstrādātiem datiem līdz modelim, salaboju sabojātos burtus, atstarpes un trūkstošo galveni, sapratu ka tukšā degvielas vertība ir piekabēm, un modelis pārspēja bāzes līniju par ~21 procentpunktu. Neizdevās panākt lielāku precizitāti un modelis neatpazina nevienu gadījumu ar 3 novertējumu. Nākamreiz izmēģinātu citu modeļa veidu vai iestatījumus, lai modelis pievērstu uzmanību retajai klasei 3.