# Engine — Protokol Doğrulama Motoru

Bu klasör, AALTP durum makinesi ve doğrulama katmanlarını uygulayan Python motorunu içerir.

## Yapı

| Dosya | Açıklama |
| --- | --- |
| `protocol_engine.py` | AALTP görev durum makinesi, HMAC imzalı eldeviriş zarfı ve geçiş doğrulama motoru |
| `guards/` | Doğrulama katmanı modülleri |
| `guards/completion_gate.py` | Tamamlama kapısı (yanlış tamamlama önleme) |
| `guards/input_sanitizer.py` | Girdi temizleme ve enjeksiyon koruması |
| `guards/code_quality_guard.py` | Kod kalitesi doğrulama kapısı |
| `guards/evidence_guard.py` | Kanıt tabanlı inceleme zorunluluğu |
| `guards/reality_check_guard.py` | Gerçeklik kontrolü (değişiklik iddiaları dosya sistemiyle karşılaştırılır) |

## Test

```bash
make test   # tests/ altında birim testlerini çalıştırır
```
