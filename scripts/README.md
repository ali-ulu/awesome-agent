# Scripts — Doğrulama Scriptleri

Bu klasör, depo ve protokol uyumluluğunu kontrol eden CLI scriptlerini içerir.

## Scriptler

| Script | Görev |
| --- | --- |
| `validate_repo.py` | Gerekli standart dosyaların depoda varlığını kontrol eder |
| `validate_handoff.py` | A2A handoff JSON dosyasının durum geçişlerini ve HMAC imzasını doğrular |
| `validate_completion.py` | Tamamlama raporunun kanıt zincirini ve hakikat kontrolünü doğrular |

## Kullanım

```bash
make validate                              # Tüm doğrulamaları çalıştır
python3 validate_repo.py                   # Repo uyumluluğu
python3 validate_handoff.py ../examples/a2a-handoff-example.json
python3 validate_completion.py ../examples/completion-report-example.json
```
