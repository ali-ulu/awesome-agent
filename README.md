# Awesome Agent SDLC — v1.0 (Docs / README / Public Positioning)

Bu paket, **Awesome Agent** projesinin **SDLC v1.0** dökümantasyon, public positioning ve AI agent yapılandırma dosyalarını içermektedir. Amacı, AI agent destekli yazılım geliştirme yaşam döngüsünü (Software Development Life Cycle) standartlaştırmak, olgunluk modeli sunmak ve farklı AI araçları (Cursor, Gemini, Claude, GitHub Copilot) için kuralları tanımlamaktır.

## Paket İçeriği

| Dosya | Açıklama |
| --- | --- |
| `README.md` | Bu dosya — paketin tanıtımı ve içerik haritası |
| `AGENTS.md` | AI agent'lar için genel davranış ve çalışma talimatları |
| `AGENT_WORKFORCE_STANDARD.md` | AI agent rolleri, sorumluluklar, izinler ve görev ayrımı (separation-of-duty) standardı |
| `A2A_HANDOFF_PROTOCOL.md` | Agent'ların işi birbirine güvenli, deterministik ve denetlenebilir şekilde devretme protokolü |
| `JUDGE_PROTOCOL.md` | Yüksek riskli işlerde doğrulama ara katmanı (verification middleware) protokolü |
| `MATURITY_MODEL.md` | AI agent entegrasyonu için olgunluk seviyesi modeli |
| `CONFORMANCE.md` | Uygunluk ve konformite gereksinimleri |
| `GOVERNANCE.md` | Yönetişim kuralları ve karar mekanizmaları |
| `CHANGELOG.md` | Sürüm değişiklik geçmişi |
| `CONTRIBUTING.md` | Katkıda bulunma yönergeleri |
| `CODE_OF_CONDUCT.md` | Davranış kuralları |
| `LICENSE` | Lisans metni |
| `Makefile` | Doğrulama ve test komutları |
| `.claude/CLAUDE_CODE.md` | Claude Code için detaylı talimatlar |
| `.claude/context.md` | Claude Code bağlam dosyası |
| `.codex/CODEX.md` | GitHub Copilot/Codex için detaylı talimatlar |
| `.codex/context.md` | Codex bağlam dosyası |
| `.cursor/rules/awesome-agent-sdlc.mdc` | Cursor için kurallar (MDC) |
| `.gemini/settings.json` | Gemini CLI ayarları |
| `GEMINI.md` / `CLAUDE.md` | Gemini ve Claude için bağlam/çalışma talimatları |
| `.github/copilot-instructions.md` | GitHub Copilot talimatları |
| `.github/pull_request_template.md` | PR şablonu |
| `.github/ISSUE_TEMPLATE/pattern.md` / `anti-pattern.md` | Örüntü ve anti-örüntü issue şablonları |
| `.github/workflows/validate.yml` | CI doğrulama iş akışı |

## Önemli Protokoller

- **A2A Handoff Protocol:** Agent'lar yüksek riskli işi doğrulanmadan diğerine devredemez.
- **JUDGE Protocol:** Doğrulama ara katmanı, işin güvenliğini ve izlenebilirliğini garantiler.
- **Agent Workforce Standard:** Roller ve izinler en küçük ayrıcalık ilkesine göre tanımlanır.

## Kullanım

1. Bu klasörü projenizin kök dizinine kopyalayın.
2. Kullandığınız AI aracı için ilgili yapılandırma dosyasını (ör. `.cursor/rules` veya `.github/copilot-instructions.md`) aktifleştirin.
3. `make validate` ile dosyaların geçerliliğini kontrol edin.
