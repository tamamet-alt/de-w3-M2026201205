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