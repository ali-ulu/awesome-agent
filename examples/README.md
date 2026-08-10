# Examples — Örnek Dosyalar

Bu klasör, protokollerin ve doğrulama scriptlerinin gerçek kullanım örneklerini içerir.

## Örnekler

| Dosya | Açıklama |
| --- | --- |
| `a2a-handoff-example.json` | A2A Handoff Protocol'e uygun geçerli bir görev eldevirişi |
| `invalid-transition-example.json` | Geçersiz durum geçişi örneği (doğrulama scripti hata döndürür) |
| `completion-report-example.json` | Doğru tamamlama raporu (Truth & Completion Guard'a uygun) |
| `bad-completion-report-example.json` | Hatalı tamamlama raporu örneği |
| `judge-decision-example.json` | JUDGE onay karar örneği |
| `small-project-crew.yaml` | Küçük proje için örnek agent ekibi |
| `enterprise-agent-team.yaml` | Kurumsal ölçekli örnek agent ekibi |

## Deneme

```bash
python3 ../scripts/validate_handoff.py a2a-handoff-example.json           # geçerli → OK
python3 ../scripts/validate_handoff.py invalid-transition-example.json    # geçersiz → HATA
python3 ../scripts/validate_completion.py completion-report-example.json  # geçerli → OK
```
