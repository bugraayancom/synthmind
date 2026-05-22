# API referansı

Bu sayfa kütüphanenin herkese açık API'sini özetler. Tüm isimler
üst düzey `synthmind` ad alanından yeniden dışa aktarılmıştır.

## Hastalar

| Sembol | Amaç |
| --- | --- |
| `Patient` | Frozen-dataclass hasta kaydı |
| `Demographics` | Yaş, cinsiyet, eğitim, medeni durum |
| `Anthropometrics` | Boy, kilo, BKİ |
| `Lifestyle` | Sigara, alkol, uyku, aktivite |
| `PsychometricBiomarkers` | PHQ-9, GAD-7, HAMD-17, MADRS, BDI-II, PCL-5, Y-BOCS, PANSS, vb. |
| `Medication` | İlaç, doz, endikasyon |

## Hastalıklar

| Sembol | Amaç |
| --- | --- |
| `Disease` | Kayıtlı tek hastalık |
| `DiseaseCategory` | DSM-5 tarzı kategori |
| `PsychConstraints` | Kontrendikasyonlar, yanıt penceresi, ittifak eşiği |
| `register(disease)` | Yeni hastalık kaydet |
| `get_disease(name)` | Arama |
| `all_diseases()` | Listele |
| `by_category(category)` | Filtrele |

## Müdahaleler

Sekiz preset:

| Sembol | Modalite | Varsayılan oturum |
| --- | --- | --- |
| `cbt_intervention` | BDT | 16 |
| `dbt_intervention` | DDT | 48 |
| `pe_intervention` | PE | 12 |
| `emdr_intervention` | EMDR | 10 |
| `ipt_intervention` | KPT | 16 |
| `act_intervention` | KKT | 12 |
| `mbct_intervention` | MBCT | 8 |
| `psychodynamic_intervention` | psikodinamik | 25 |

> Kanonik İngilizce API tablosunun tamamı için bkz. [`docs/en/api.md`](../en/api.md).
