# Tests — Birim Testleri

Bu klasör, protokol motorunun birim testlerini içerir.

## Testler

| Dosya | Kapsam |
| --- | --- |
| `test_protocol_engine.py` | AALTP durum makinesi, eldeviriş zarfı, HMAC imza ve JUDGE geçiş doğrulaması |
| `test_truth_and_completion_guards.py` | Truth & Completion Guard katmanları (gerçeklik kontrolü, kanıt zorunluluğu) |

## Çalıştırma

```bash
make test                    # Tüm testler
python3 -m unittest discover -s tests   # Alternatif
```
