# Azərbaycanda əmlak qiymətləri — şəhər, rayon və metro üzrə aylıq median qiymətlər

Azərbaycanda mənzil, həyət evi, torpaq və ofislərin satış və kirayə üzrə median elan qiymətləri. Rəqəmləri hər ay
[Birev](https://birev.az) daşınmaz əmlak elanları saytı qeydə alır. Bakı rayonlar və metro stansiyaları üzrə bölünür.

Eyni rəqəmlər canlı, qrafiklərlə: [birev.az/qiymetler](https://birev.az/qiymetler)
([Bakı](https://birev.az/qiymetler/baki)). Kaggle-da:
[birevaz/azerbaijan-property-prices](https://www.kaggle.com/datasets/birevaz/azerbaijan-property-prices).
English: [README.md](README.md).

## Fayl

`data/birev_prices_monthly.csv` — bütün aylar, bütün yerlər: hər sətir bir rəqəmdir. UTF-8, vergüllə ayrılmış, ilk
sətir sütun adlarıdır.

Hər ayın 2-də yenilənir. Ayın rəqəmləri həmin ayın 1-də saat 03:50-də (Bakı vaxtı) hesablanır; ay ərzində 5 elana çatan
qrup həmin gün qeydə alınır (`filed_on`). Qeydə alınmış rəqəm dəyişdirilmir: keçmiş ay faylın bütün sonrakı
versiyalarında eyni qalır, yeni ay yalnız sətir əlavə edir.

## Sütunlar

| Sütun | Mənası |
|---|---|
| `period` | Ay, `YYYY-MM`. |
| `filed_on` | Rəqəmin hesablandığı gün, `YYYY-MM-DD`. |
| `level` | `country` (bütün Azərbaycan), `city` (şəhər), `district` (şəhərin rayonu) və ya `metro` (Bakı metro stansiyasının ətrafı). |
| `city` | Şəhərin saytdakı ünvanda adı (`baki`, `sumqayit`, `gence`…). `country` üçün boş. |
| `city_name_az`, `city_name_ru`, `city_name_en` | Şəhərin adı azərbaycan, rus və ingilis dilində. |
| `place` | Rayonun və ya stansiyanın ünvanda adı. `country` və `city` üçün boş. |
| `place_name_az`, `place_name_ru`, `place_name_en` | Rayonun və ya stansiyanın adı. |
| `deal` | `sale` (satış), `rent` (aylıq kirayə) və ya `daily_rent` (günlük kirayə, bir gecə). |
| `category` | `apartment` (bütün mənzillər), `apartment_new_building` (yeni tikili), `apartment_old_building` (köhnə tikili), `house` (həyət evi / bağ evi), `land` (torpaq), `office` (ofis). Yeni tikilidə mənzil həm `apartment`, həm `apartment_new_building` sayılır. |
| `median_price` | Median elan qiyməti, tam manat. |
| `price_unit` | Satış üçün `AZN`, kirayə üçün `AZN/month`, günlük kirayə üçün `AZN/night`. |
| `median_price_per_m2_azn` | 1 m²-in median elan qiyməti, tam manat. Yalnız satış; qalanlarında və torpaqda boş. |
| `listings` | Medianın hesablandığı elanların sayı. |

Rayon və metro sətirləri yalnız mənzillər (`apartment`) üçündür, satış və kirayə.

Yeni sütun olarsa, sona əlavə olunur; heç biri adı dəyişdirilmir və silinmir.

## Rəqəmlər necə hesablanır

- O an birev.az-da dərc olunmuş, qiyməti olan elanlar: saytın öz elanları və digər Azərbaycan elan saytlarından
  gətirilənlər. Hər elan bir dəfə sayılır.
- Orta deyil, median: bir neçə lüks elan ortanı yuxarı çəkərdi.
- Qrup yalnız ən azı 5 elan olduqda qeydə alınır.
- Bunlar **elan qiymətləridir**, evlərin satıldığı və ya kirayə verildiyi qiymətlər deyil.

## Məhdudiyyətlər

- Tarixçə 2026-cı ilin noyabrından başlayır.
- 2026-cı ilin noyabrında sayt digər saytlardan xeyli çox kirayə elanı gətirməyə başladı (Bakıda kirayə mənzil:
  noyabr üçün 663 elan, dekabr üçün 1 545), onların çoxu ucuzdur: bu iki ayın kirayə sətirləri fərqli seçmələrdir.
  Kirayəni 2026-cı ilin dekabrından müqayisə edin.
- Rayon və ya stansiya ayda yalnız 5 və daha çox elanı olduqda görünür.

## Lisenziya

[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.az).
Məlumatları istifadə edin, paylaşın və dəyişin, kommersiya məqsədilə də — mənbəni və keçidi göstərməklə:

> Mənbə: Birev, [birev.az/qiymetler](https://birev.az/qiymetler)

## Əlaqə

info@birev.az · [birev.az](https://birev.az)
