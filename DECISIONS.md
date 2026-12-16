# Dizayn qərarları

## 1. Dənəvərlik
**Seçim:** fakt cədvəlində bir sətir = bir bilet satışı əməliyyatı (`event_id`).
**Rədd edilən alternativ:** filial üzrə gündəlik aqreqat sətir.
**Səbəb:** aqreqatda tamaşaçı və film detalı itir, top-3 film və SCD 2 sorğularını yazmaq mümkün olmur. Detallı sətirdən aqreqatı hər zaman hesablamaq olar, əksinə yox.

## 2. Surroqat açar
**Seçim:** `dim_person.person_key`, ardıcıllıqla (sequence) verilən mənasız ədəd.
**Rədd edilən alternativ:** `person_id`-ni birbaşa açar kimi istifadə etmək.
**Səbəb:** SCD 2-də eyni tamaşaçının bir neçə versiyası olur (filial/plan dəyişəndə), ona görə `person_id` unikal deyil. Hər versiyanın öz açarı lazımdır ki, hər satış o anda qüvvədə olan versiyaya bağlansın.

## 3. SCD tipi
**Seçim:** SCD tip 2 (`valid_from`, `valid_to`, `is_current`) tamaşaçı ölçüsü üçün.
**Rədd edilən alternativ:** SCD tip 1 (üzərinə yazmaq).
**Səbəb:** tamaşaçı filialını dəyişəndə köhnə satışlar köhnə filiala aid qalmalıdır. SCD 1-də bütün keçmiş satışlar cari filiala düşər və filial üzrə tarixi hesabat yanlış olar (5e sorğusunda iki üsulun fərqi bunu göstərir).
