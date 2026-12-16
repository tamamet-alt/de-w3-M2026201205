# Həftə 3 — Ulduz sxemi və analitik SQL

**Ad, soyad:** Temamet Khelilova
**Tələbə ID:** 2026201205 · **Qrup:** M656a
**Domen:** kinoteatr (tamaşaçı, film, bilet)
**Filiallar:** Yasamal, Binəqədi, Nərimanov

## 1. Domenin təhlili

Biznes prosesi: kinoteatr şəbəkəsinin üç filialında (Yasamal, Binəqədi,
Nərimanov) tamaşaçılara film biletlərinin satışı. Hər tamaşaçının filialı
və planı (standart və ya premium) var və bunlar zamanla dəyişə bilir.
Hər satış qeydi hansı tamaşaçının, hansı filmə, hansı filialda və hansı
tarixdə neçə bilet aldığını göstərir (1–4 bilet). Gəlir bilet sayı ilə
filmin qiymətinin hasili kimi hesablanır.

**Dənəvərlik (grain):** fakt cədvəlində bir sətir bir tamaşaçının bir
tarixdə bir filialda bir filmə etdiyi bir bilet satışı əməliyyatıdır
(`event_id`), 1–4 bilet ilə.

**Qeyd:** `events` faylında qiymət yoxdur, yalnız `quantity` var. Qiymət
`items` (film) cədvəlindədir, ona görə gəlir `quantity * price` kimi
hesablanır.

**Faktlar:** `quantity` (bilet sayı), `unit_price` (film qiyməti),
`amount` (gəlir = quantity × unit_price).

**Ölçülər:** `dim_date` (nə vaxt), `dim_person` (kim; filial və plan
dəyişdiyi üçün SCD 2), `dim_item` (nə; film, kateqoriya, qiymət),
`dim_branch` (harada; satışın baş verdiyi filial).

## 2. Cədvəllərdəki sətir sayları

```
       table_name  row_count
         dim_date        332
       dim_branch          3
         dim_item        300
       dim_person        845
fact_ticket_sales      25000
```

## 3. Sorğu nəticələri (ilk sətirlər)

### SCD 2: ən çox versiyası olan tamaşaçı

```
 person_key  person_id         name    branch     plan valid_from   valid_to  is_current
        789        789 tamaşaçı_789  Binəqədi  premium 2026-01-01 2026-07-31       False
        843        789 tamaşaçı_789  Binəqədi  premium 2026-08-01 2026-08-31       False
        844        789 tamaşaçı_789 Nərimanov standart 2026-09-01 9999-12-31        True
```

### 5a. Filial üzrə aylıq hadisə sayı və gəlir

```
branch_name  year  month  event_count  tickets  revenue
   Binəqədi  2026      1          769   1936.0 40974.41
   Binəqədi  2026      2          767   1859.0 38478.89
   Binəqədi  2026      3          754   1904.0 39020.18
   Binəqədi  2026      4          772   1875.0 38655.11
   Binəqədi  2026      5          764   1880.0 39646.54
   Binəqədi  2026      6          757   1887.0 40113.70
... (cəmi 33 sətir)
```

### 5b. Hər ayın top-3 filmi

```
 year  month  rnk    title  revenue
 2026      1    1 film_233  1433.20
 2026      1    2  film_77  1360.45
 2026      1    3 film_184  1331.44
 2026      2    1  film_14  1208.68
 2026      2    2 film_233  1146.56
 2026      2    3 film_125  1083.60
... (cəmi 33 sətir)
```

### 5c. Filial üzrə aylıq artım faizi

```
branch_name month_start  revenue  prev_revenue  growth_pct
   Binəqədi  2026-01-01 40974.41           NaN         NaN
   Binəqədi  2026-02-01 38478.89      40974.41        -6.1
   Binəqədi  2026-03-01 39020.18      38478.89         1.4
   Binəqədi  2026-04-01 38655.11      39020.18        -0.9
   Binəqədi  2026-05-01 39646.54      38655.11         2.6
   Binəqədi  2026-06-01 40113.70      39646.54         1.2
... (cəmi 33 sətir)
```

### 5d. Heç vaxt satılmamış filmlər

```
Empty DataFrame
Columns: [item_id, title, category, price]
Index: []
```

### 5e. SCD 2 və SCD 1 üzrə filial gəliri

```
branch_name  revenue_scd2  revenue_scd1  difference  difference_pct
   Binəqədi     415952.23     408602.40    -7349.83           -1.77
  Nərimanov     413208.56     423359.23    10150.67            2.46
    Yasamal     470992.76     468191.92    -2800.84           -0.59
```
