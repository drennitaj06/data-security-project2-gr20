# Sulmi ndaj Vigenère Cipher me Analizë Frekuencore (Shqip)

## Përshkrimi i Projektit

Ky projekt implementon një sulm ndaj **Vigenère Cipher**, duke përdorur **analizën frekuencore në gjuhën shqipe**, në rastin kur **gjatësia e çelësit është e njohur paraprakisht**.

Qëllimi është të rikuperohet çelësi dhe të dekriptohet teksti i enkriptuar (ciphertext), duke u bazuar në karakteristikat statistikore të gjuhës shqipe.

---

## Ideja Kryesore

Nëse dihet gjatësia e çelësit:

* Ciphertext ndahet në **segmente**
* Çdo segment përfaqëson një **Caesar cipher**
* Për çdo segment:

  * Testohen të gjitha zhvendosjet (0–25)
  * Krahasohen frekuencat me një model të gjuhës shqipe
* Zgjidhen zhvendosjet më të mira dhe kombinohen për të gjetur çelësin optimal

---

## Struktura e Projektit

```
.
├── analiza.py         # Logjika kryesore për gjetjen e çelësit
├── frekuenca.py       # Ndërtimi i modelit frekuencor
├── vigenere.py        # Enkriptim / dekriptim
├── encrypt.py         # Script për enkriptim
├── main.py            # Script për sulmin (dekriptimin)
├── utils.py           # Funksione ndihmëse për file
│
├── data/
│   ├── ciphertext.txt
│   └── korpus_shqip.txt
│
└── results/
    └── decrypted.txt
```

---

## Metodat e Përdorura

### 1. Analiza Frekuencore

* Ndërtohet një model probabiliteti nga një korpus shqip
* Përdoret për të vlerësuar sa “natyrshëm” duket një tekst

### 2. Scoring Function

Çdo kandidat vlerësohet me:

* **Negative Log-Likelihood (NLL)**
* **Chi-Square Test**
* **Bonus për bigram/trigram të zakonshme**

### 3. Kombinimi i Kandidatëve

* Për çdo segment merren **top N zhvendosjet**
* Kombinohen me `itertools.product`
* Zgjidhet çelësi me rezultatin më të mirë global

---

## Si të Përdoret

### 1. Enkriptimi

Ekzekuto:

```bash
python encrypt.py
```

Opsionet:

* Fut plaintext manualisht ose nga file
* Jep çelës manual ose gjenero random

Rezultati ruhet në:

```
data/ciphertext.txt
```

---

### 2. Sulmi (Dekriptimi)

Ekzekuto:

```bash
python main.py
```

Do të kërkohet:

* Gjatësia e çelësit

Rezultati:

* Çelësi i gjetur
* Teksti i dekriptuar
* Ruhet në:

```
results/decrypted.txt
```

---

## Kërkesat për Korpusin

Për rezultate të mira, korpusi duhet të jetë:

* I gjatë
* I larmishëm (tema të ndryshme)
* I pastër (pa shumë simbole)

Shembulli aktual:

```
data/korpus_shqip.txt
```

---

## Rezultati

Shembull output:

```
Çelësi i gjetur: ABCD
Teksti i dekriptuar:
PRISHTINA ESHTE KRYEQYTETI I KOSOVES...
```

---

## Përmirësime të Mundshme

* Zbulimi automatik i gjatësisë së çelësit (Kasiski / IC)
* Përdorimi i n-gram më të avancuar (quadgrams)
* Optimizim i performancës për çelësa të gjatë
* GUI ose web interface

---

## Autor

Projekt i realizuar nga studentët Dren Nitaj, Donat Hasani, Drenis Bajrami, Dren Kelemendi në kuadër të lëndës Siguria e të dhënave, në drejtimin **Inxhinieri Kompjuterike dhe Softuerike**.

---

## Licenca

Ky projekt është për qëllime edukative dhe mund të përdoret/modifikohet lirshëm.
