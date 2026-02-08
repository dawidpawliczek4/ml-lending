---
marp: true
theme: gaia
_class: lead
paginate: true
backgroundColor: #fff
backgroundImage: url('https://marp.app/assets/hero-background.svg')
style: |
  section { font-family: 'Arial', sans-serif; padding:30px }
  h1 { color: #2c3e50; }
  h2 { color: #e74c3c; }
  strong { color: #2980b9; }
---

<!-- _class: lead -->

# ML w Ocenie Ryzyka Kredytowego

### Projekt Zaliczeniowy - Lending Club Dataset

---

## 1. Kontekst Biznesowy i Definicja Problemu

**Dylemat Banku:**
* **False Positive (Błąd I rodzaju):** Udzielenie kredytu osobie, która go nie spłaci (koszt: utrata kapitału).
* **False Negative (Błąd II rodzaju):** Odrzucenie dobrego klienta (koszt: utracone odsetki).

> **Główny Cel:** Budowa modelu klasyfikacyjnego, który maksymalizuje zysk portfela kredytowego, a nie tylko trafność predykcji.
---

## 2. Definicja Problemu


**Proces filtrowania ("Cleaning the Noise"):**
1. **Selekcja Biznesowa:** Analiza wyłącznie wniosków zaakceptowanych przez bank.
2. **Definicja Etykiet:** Wykluczenie pożyczek w toku (*Current*). Model musi uczyć się na historiach zakończonych: **Fully Paid** vs **Charged Off**.
   * Wynik: **1 344 936 wierszy** i **151 kolumn**
3. **Audyt Merytoryczny:** Usunięcie cech nieużytecznych oraz *Data Leakage*.
   * Finał: **111 czystych kolumn** gotowych do modelowania.

---

## 3. Utrudnienia
**Główne utrudnienia:**
* **Niezbalansowanie klas:** Proporcja **80/20** (Accuracy jako myląca metryka).
* **Wymiarowość:** Konieczność redukcji (PCA) lub selekcji cech (Feature Importance).
* **Cel finalny:** Maksymalizacja **ROC AUC**.

___

## 3. Utrudnienia (cd.)

**Problem z Accuracy (Trafnością):**
* Przy naszych danych (80% Paid / 20% Default) model, który zawsze mówi "klient spłaci", osiągnie **80% Accuracy**, mimo że nie wykryje **żadnego** ryzyka.

**Rozwiązanie: ROC AUC (Area Under the Curve):**
* **Definicja:** Mierzy zdolność modelu do rozróżniania klas. To prawdopodobieństwo, że losowo wybrany "zły" klient otrzyma wyższy wynik ryzyka niż losowo wybrany "dobry".
* **Zaleta:** Jest niewrażliwa na niezbalansowanie klas.

---


## 4. Modelowanie: LightGBM vs Reszta



<div style="transform: scale(0.7); transform-origin: top left;">

| Model | AUC | Czas Treningu | Wnioski |
| :--- | :---: | :---: | :--- |
| **LightGBM** | **0.7248** | **35s** | **Zwycięzca (Szybkość + Precyzja)** |
| XGBoost | 0.7230 | 42s | Bardzo stabilny, ale wolniejszy |
| Random Forest | 0.7207 | 34s | Solidny baseline, brak overfitingu |
| Logistic Reg. | 0.7170 | 10s | Bardzo szybki |
| Decision Tree | 0.6953 | 31s | Wysoka tendencja do błędu |
| KNN | 0.6804 | 34s | Najsłabszy wynik |

</div>

---


## 5. Inżynieria Cech (Feature Engineering)

Zastosowano trzyetapowy proces optymalizacji zestawu cech:

**1. Budowa wskaźników domenowych:**
* **Stabilność kredytowa:** Zamiana dat na staż kredytowy (`credit_history_years`).
* **Wskaźniki obciążenia:** Stworzenie cech relatywnych `loan_income_ratio` oraz `installment_income_ratio` – lepiej oddają zdolność do spłaty niż surowe kwoty.

--- 

## 5. Inzyniera Cech (cd.)

**2. Automatyczna redukcja kolinearności:**
* Efekt: pogorszenie wyników modelu

**3. Transformacja logarytmiczna ($log1p$):**
* Efekt: pogorszenie wyników modelu

**Dlaczego?** Uzywamy modelu drzewiastego.

---


## 6. NLP na `emp_title`

Kolumna `emp_title` (tytuł zawodowy) ma **378,352 unikalnych wartości**.
Ciezko tutaj zrobic prosty oneh-ot encoding. Trzeba zrobić NLP - i to solidne - w kolumnie są literówki i niespójne nazwy.

1.  **Cleaning tekstu** (lowercase, usunięcie znaków specjalnych).
2.  **TF-IDF + SVD** (30 komponentów): Zamiana tekstu na wektory liczbowe.
3.  **FastText** - w przyszłości

---


## 6. Przetwarzanie cech tekstowych (cd.)


<div style="display: flex; align-items: center; gap: 40px;">

<div style="flex: 1;">

![width:700px](nlp.png)

</div>

<div style="flex: 1;">

**Istotność:** Komponenty SVD weszły do wysokich pozycji w feature importance. 

**Wyniki:** AUC ROC wzrosła bardziej niż w punkcie 5.

</div>

</div>

---


## 7. XAI: Dlaczego ufamy modelowi?

<div style="display: flex; align-items: flex-start; gap: 20px;">

<div style="flex: 1.5;">

![width:700px](shap-summary.png)

</div>

<div style="flex: 1; font-size: 0.73em;">

### Jak czytać ten wykres?
* **Oś Y:** Globalna ważność cech. (rozpiętość kropek)
* **Oś X:** Siła i kierunek wpływu (w prawo zwiększa ppb. klasy 1 - fully paid).
* **Kropka:** Pojedynczy wiersz danych (obserwacja).
* **Kolor czerwony:** Wysoka wartość cechy.
* **Kolor niebieski:** Niska wartość cechy.
* **Położenie na X:** Wpływ konkretnej wartości na decyzję modelu.

</div>

</div>

---


## 7. XAI: Dlaczego ufamy modelowi?

<div style="display: flex; align-items: flex-start; gap: 20px;">

<div style="flex: 1.5;">

![width:700px](shap-one.png)

</div>

<div style="flex: 1; font-size: 0.75em;">

### Jak czytać ten wykres?
* **Niebieski** pasek w lewo – zmniejsza ppb. spłaty.
* **Czerwony** pasek w prawo – zwiększa ppb. spłaty.
* **Analiza przypadku**: Mamy do czynienia z klientem bardzo ryzykownym – żadna z jego cech (z top 15) nie podwyższa szansy na spłatę zobowiązania.

</div>

</div>

---

## 7. XAI: Dlaczego ufamy modelowi


![width:800px](shap-one-2.png)

---


## 7. XAI: Dlaczego ufamy modelowi


<div style="display: flex; align-items: flex-start; gap: 20px;">

<div>

![width:700px](dice-setup.png)


</div>

<div>

![width:500px](dice.png)

</div>

</div>

---


<!-- _class: lead -->



# Dziękuję za uwagę!
*Pytania?*
