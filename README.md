# MAXXX OS

**Local-First AI Orchestration Agent for Social Media Management**

[![Deploy to Vercel](https://vercel.com/button)](https://maxxx-os.vercel.app)

**Live Dashboard:** https://maxxx-os.vercel.app

MAXXX OS is a privacy-focused, anti-API alternative to social media management tools. It uses local LLMs (Ollama + Hermes/Qwen) and Playwright browser automation to post to 20+ platforms without cloud dependencies.

## Features

- **Zero Cloud APIs** - All processing happens locally
- **20 Platform Support** - X, LinkedIn, GitHub, Reddit, Instagram, YouTube, and more
- **Local LLM Intelligence** - Hermes 3 for autonomous decision-making
- **Browser Automation** - Uses your real Chrome profile (no re-login needed)
- **Golden Lint Rules** - 40 rules across 20 platforms for optimal posting
- **Voice Input** - Speak your content ideas
- **Analytics** - Track post performance
- **Scheduling** - Queue posts for optimal timing

## Quick Start

### Prerequisites

1. **Python 3.10+**
2. **Ollama** - Install from [ollama.ai](https://ollama.ai)
3. **Chrome Browser** - With logged-in social accounts

### Installation

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/maxxx-os.git
cd maxxx-os

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install chromium

# Pull Ollama models
ollama pull hermes3:8b
ollama pull qwen2.5:7b

# Start Ollama (if not running)
ollama serve
```

### Running

```bash
# Start the UI
python -m streamlit run main.py

# Or use the orchestrator directly
python orchestrator.py "Your content idea" x
```

## Architecture

```
maxxx-os/
├── brain.py              # AI orchestration (Hermes agent)
├── agent.py              # ReAct agent loop
├── tools.py              # Tool definitions for agent
├── orchestrator.py       # High-level task management
├── draft_generator.py    # Content generation pipeline
├── golden_lint.py        # 40-rule validation system
├── playwright_engine.py  # Browser automation
├── ollama_client.py      # Local LLM integration
├── vault_reader.py       # Obsidian vault reader
├── voice_pipeline.py     # Speech-to-text
├── memory.py             # Conversation memory
├── analytics.py          # Performance tracking
├── scheduler.py          # Post scheduling
├── media_handler.py      # Image/media processing
├── retry_handler.py      # Error recovery
├── config.py             # Configuration management
├── logger.py             # Logging system
├── main.py               # Streamlit UI
└── vault/                # Platform rules & brand voice
    ├── 00-Core/
    └── 10-Platforms/
```

## Team Collaboration

### Branch Strategy

- `main` - Stable, tested code
- `dev` - Integration branch
- Feature branches: `feature/frontend`, `feature/llm`, `feature/browser`, `feature/analytics`

### Pull Request Process

1. Create feature branch from `dev`
2. Make changes
3. Test locally
4. Submit PR to `dev`
5. Review and merge

## Platform Support

| Platform | Status | Auto-Post |
|----------|--------|-----------|
| X (Twitter) | ✅ | Staged |
| LinkedIn | ✅ | Staged |
| GitHub | ✅ | Staged |
| Reddit | ✅ | Staged |
| Dev.to | ✅ | Staged |
| Instagram | ✅ | Staged |
| YouTube | ✅ | Staged |
| Threads | ✅ | Staged |
| Facebook | ✅ | Staged |
| + 11 more | ✅ | Staged |

## License

MIT

## Acknowledgments

- Built for hackathon submission
- Powered by Ollama, Playwright, and Streamlit

<!-- UB-MONEY-PLAN-2027 -->
## 25 Money-Making Improvements (2027)

*Tailored to `MAXXX-OS` from its repository inventory (ai_agent, python, static_html). Static hosting via Freebuff + Cloudflare Pages; payments via Stripe/Lemon Squeezy + Cloudflare Workers.*

1. **Positioning** - Write a single paid-grade positioning line for `MAXXX-OS` that names the buyer, the exact outcome, and why the Python implementation beats a generic alternative; put it in the README hero and the Freebuff landing page above the fold. **Specific angle:** Python codebase with 63 tracked files (.md (27), .py (27), .jsonl (3)) on `main`.
2. **Offer ladder** - Define a free tier plus a paid Pro tier for `MAXXX-OS` using its existing 63-file scope: free = core local use, Pro = exports/cloud sync/team seats; document the exact boundary in a pricing table. **Specific angle:** existing description: "Local-First AI Orchestration Agent - Zero Cloud APIs | Dashboard: https://maxxx-os.vercel.app".
3. **Pricing page** - Ship a static `/pricing.html` on Freebuff/Cloudflare with 3 plans (Free, Pro, Team) and annual discount, linked from the `MAXXX-OS` README and app menu; use real numbers, not 'contact us'. **Specific angle:** entry/config files already present: README.md, main.py, public/index.html.
4. **Payments** - Connect Stripe Checkout or Lemon Squeezy to `MAXXX-OS` and sell a single `Pro` product + a yearly subscription; keep all payment logic serverless (Cloudflare Worker) so there is no server to maintain. **Specific angle:** homepage currently set to https://maxxx-os.vercel.app.
5. **License keys** - Add offline-friendly license key validation for `MAXXX-OS` using signed tokens in a Worker + KV, with a 7-day trial and clear restore-purchase flow by email. **Specific angle:** README exists and can host the offer + install path.
6. **Freebuff + Cloudflare** - Deploy the static front end of `MAXXX-OS` via Freebuff with Cloudflare Pages DNS, enable HTTPS/HTTP3, set `_redirects` for SPA routes, and put the live URL in the GitHub homepage field. **Specific angle:** no GitHub Actions workflow detected yet.
7. **Serverless backend** - Move any stateful feature of `MAXXX-OS` to Cloudflare Workers + KV/D1/R2 (or Supabase free tier) so sync, history, and uploads work without renting a VPS. **Specific angle:** no `.env.example` detected yet.
8. **SEO** - Add unique `<title>`, meta description, Open Graph image, canonical URL, `sitemap.xml`, `robots.txt`, and JSON-LD SoftwareApplication schema to `MAXXX-OS`'s hosted page. **Specific angle:** 8 external URL reference(s) to audit for privacy/telemetry.
9. **Lead capture** - Place an email waitlist / 'get the Pro update' form on `MAXXX-OS`'s landing page backed by a Cloudflare Worker + Resend (or Buttondown), and confirm opt-in in the README. **Specific angle:** none license, public visibility, ~0.1 KB repo size.
10. **Analytics** - Add privacy-first Cloudflare Web Analytics or Plausible to `MAXXX-OS` (no cookie banner, no GA), and track only 3 events: landing view, signup, checkout start. **Specific angle:** Python entry points can be packaged as a pip/CLI product or a hosted Worker-compatible API.
11. **First-60-seconds win** - Build an interactive or one-click demo for `MAXXX-OS` that shows the core payoff within 60 seconds, reusing existing 0 asset(s)/config instead of a README-only description. **Specific angle:** agent workflow can be sold as a template, SaaS seat, or done-for-you setup.
12. **Visual proof** - Record a 30-45 second silent screen capture of `MAXXX-OS` in action, convert to WebP/GIF, and embed it in the README and Freebuff hero; add 3 annotated screenshots of the paid feature. **Specific angle:** Python codebase with 63 tracked files (.md (27), .py (27), .jsonl (3)) on `main`.
13. **Docs & quickstart** - Add `docs/quickstart.md`, `docs/features.md`, and `docs/faq.md` for `MAXXX-OS` with copy-paste commands for Python; answer the top 5 pre-purchase objections inside the FAQ. **Specific angle:** existing description: "Local-First AI Orchestration Agent - Zero Cloud APIs | Dashboard: https://maxxx-os.vercel.app".
14. **Trust & legal** - Publish `PRIVACY.md`, `TERMS.md`, and a 14-day refund note for `MAXXX-OS`; state explicitly what data stays local (important for public repos) and what, if anything, leaves the browser. **Specific angle:** entry/config files already present: README.md, main.py, public/index.html.
15. **Accessibility** - Audit `MAXXX-OS` for keyboard navigation, focus rings, contrast, ARIA labels, and reduced-motion support; fix the top 5 issues and claim WCAG 2.1 AA readiness on the landing page. **Specific angle:** homepage currently set to https://maxxx-os.vercel.app.
16. **Performance** - Set a budget for `MAXXX-OS`: <150 KB initial JS/CSS, WebP images, lazy-loaded routes, Cloudflare cache rules; measure with Lighthouse and publish the score in the README. **Specific angle:** README exists and can host the offer + install path.
17. **Reliability** - Add explicit empty/error/offline states to `MAXXX-OS` (especially around failed third-party requests), plus a 'reset to defaults' action so a bad config never strands a paying user. **Specific angle:** no GitHub Actions workflow detected yet.
18. **Security hygiene** - Audit `MAXXX-OS` for hardcoded secrets, unsafe external URLs (8 URL reference(s) found), CSP headers on Cloudflare, and `npm audit`/`pip-audit`; add `.env.example` if missing. **Specific angle:** no `.env.example` detected yet.
19. **CI/CD** - Add `.github/workflows/deploy.yml` for `MAXXX-OS` that lints/tests on PR and deploys the static build to Freebuff/Cloudflare Pages on push to `main`. **Specific angle:** 8 external URL reference(s) to audit for privacy/telemetry.
20. **Tests** - Add an automated smoke test for the money path of `MAXXX-OS`: app loads, core action succeeds, pricing/CTA renders, checkout link resolves; gate releases on it. **Specific angle:** none license, public visibility, ~0.1 KB repo size.
21. **Changelog** - Maintain `CHANGELOG.md` for `MAXXX-OS` with dated 'Pro feature shipped' entries; turn the 0 open issue(s) into public roadmap cards so buyers see momentum. **Specific angle:** Python entry points can be packaged as a pip/CLI product or a hosted Worker-compatible API.
22. **Support** - Add GitHub issue templates (bug / feature / billing) and a support email/FAQ link for `MAXXX-OS`; publish an SLA expectation ('reply within 48h') to justify a paid tier. **Specific angle:** agent workflow can be sold as a template, SaaS seat, or done-for-you setup.
23. **Upsell** - Design one high-margin add-on for `MAXXX-OS`: paid templates, team seats, priority support, or a done-for-you setup call; surface it only after the user's first successful result. **Specific angle:** Python codebase with 63 tracked files (.md (27), .py (27), .jsonl (3)) on `main`.
24. **Distribution** - List `MAXXX-OS` on Product Hunt, GitHub Topics, Indie Hackers, AlternativeTo, and relevant niche directories; write one launch post tied to the Freebuff live URL and the Python stack. **Specific angle:** existing description: "Local-First AI Orchestration Agent - Zero Cloud APIs | Dashboard: https://maxxx-os.vercel.app".
25. **30-day revenue test** - Run a 30-day experiment for `MAXXX-OS`: target 100 landing visits, 10 email signups, 3 paid checkouts; publish the numbers in `docs/revenue-log.md` and double down on the highest-converting channel. **Specific angle:** entry/config files already present: README.md, main.py, public/index.html.
<!-- /UB-MONEY-PLAN-2027 -->
