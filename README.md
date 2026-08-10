<div align="center">

# Awesome Agent SDLC

**AI Agent Destekli Yazılım Geliştirme Yaşam Döngüsü — Standart Dökümantasyon Deposu**

[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.0-blue)](https://github.com/ali-ulu/awesome-agent)
[![Awesome](https://cdn.rawgit.com/sindresorhus/awesome/d7305f38d29fed78fa85652e3a63e154dd8e8829/media/badge.svg)](https://github.com/sindresorhus/awesome)
[![Last Commit](https://img.shields.io/github/last-commit/ali-ulu/awesome-agent/main)](https://github.com/ali-ulu/awesome-agent/commits/main)
[![Stars](https://img.shields.io/github/stars/ali-ulu/awesome-agent?style=social)](https://github.com/ali-ulu/awesome-agent/stargazers)

**Protokoller:** [A2A Handoff](A2A_HANDOFF_PROTOCOL.md) · [JUDGE](JUDGE_PROTOCOL.md) · [Workforce Standard](AGENT_WORKFORCE_STANDARD.md) · [Maturity Model](MATURITY_MODEL.md)

</div>

---

## Hakkında

**Awesome Agent SDLC**, AI agent'larla yazılım geliştirmenin güvenli, deterministik ve denetlenebilir şekilde yapılmasını sağlayan açık kaynak bir standart dökümantasyon deposudur. Depo; AI agent rollerini, handoff protokollerini, doğrulama katmanlarını ve olgunluk modelini tanımlar; Cursor, Gemini, Claude ve GitHub Copilot ile doğrudan entegre olur.

| Özellik | Açıklama |
| --- | --- |
| **A2A Handoff Protocol** | Agent'lar işi yapılandırılmış zarf (structured envelope) ve durum makinesi ile birbirine devreder |
| **JUDGE Protocol** | Yüksek riskli işler için doğrulama ara katmanı (verification middleware) |
| **Agent Workforce Standard** | Roller, izinler ve görev ayrımı (separation-of-duty) |
| **Maturity Model** | Level 0 (Prompt Chaos) → Level 5'e uzanan olgunluk seviye modeli |
| **Çoklu AI Araç Desteği** | Cursor (.mdc), Gemini, Claude, GitHub Copilot yapılandırmaları |
| **CI/CD Entegrasyonu** | `.github/workflows/validate.yml` ile otomatik doğrulama |

## Kurulum

Depoyu projenizin kök dizinine klonlayın veya ilgili dosyaları kopyalayın:

```bash
git clone https://github.com/ali-ulu/awesome-agent.git
cd awesome-agent
```

Kullandığınız AI aracı için ilgili yapılandırma dosyalarını aktifleştirin:

| Araç | Dosya |
| --- | --- |
| Cursor | `.cursor/rules/awesome-agent-sdlc.mdc` |
| Gemini CLI | `.gemini/settings.json` + `GEMINI.md` |
| Claude | `CLAUDE.md` |
| GitHub Copilot | `.github/copilot-instructions.md` |

## Kullanım

Doğrulama işlemlerini çalıştırmak için:

```bash
make validate   # Repo, handoff ve completion doğrulamalarını çalıştırır
make test       # Test paketini çalıştırır
```

A2A handoff protokolüne göre bir görev zinciri tanımlarken her eldevirişin bir **AALTP_Task** zarfı içinde taşınmasını sağlayın:

```text
[DRAFT] → [PROPOSED] → [DESIGNED] → [EXECUTED] → [VERIFIED] → [STAGED] → [DEPLOYED]
   REQ/Planner   Architect      Developer      Test/Validation      JUDGE        Release/Ops
```

JUDGE onayı olmadan hiçbir yüksek riskli iş bir sonraki aşamaya geçemez.

## Olgunluk Modeli (Maturity Model)

| Seviye | Ad | Kontrol Seviyesi |
| --- | --- | --- |
| Level 0 | Prompt Chaos | Kontrol yok, çok yüksek risk |
| Level 1 | Assisted Development | İnsan onayı ve manuel test |
| Level 2 | Reviewed Agent | Standart eldeviriş, incelemeli |
| Level 3 | Governed Agent | Policy-driven, ölçülebilir |
| Level 4 | Autonomous Agent | Yüksek otomasyon, tam denetim |
| Level 5 | Optimized Agent Workforce | Kendi kendini iyileştiren sistem |

## Katkıda Bulunma

Katkılarınızı memnuniyetle karşılıyoruz. Lütfen `CONTRIBUTING.md` dosyasını inceleyin. Sorun bildirmek veya örnek (pattern/anti-pattern) paylaşmak için issue şablonlarını kullanabilirsiniz.

## Lisans

Bu proje [MIT License](LICENSE) altında lisanslanmıştır.

## Bağlantılar

- **Depo:** [github.com/ali-ulu/awesome-agent](https://github.com/ali-ulu/awesome-agent)
- **CHANGELOG:** [Sürüm geçmişi](CHANGELOG.md)
- **Yönetişim:** [GOVERNANCE.md](GOVERNANCE.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
