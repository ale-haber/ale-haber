<img width="100%" src="assets/hero.svg" alt="Alessandro Haber. I break systems on paper so they hold up in the real world. The chart is output from my own stablecoin simulator: the same shock, one parameter changed, and the system collapses." />

<p align="center">
  <a href="https://www.linkedin.com/in/alehaber/"><img src="https://img.shields.io/badge/LinkedIn-alehaber-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white&labelColor=0a0e12" alt="LinkedIn"/></a>
  <a href="https://stemise.org"><img src="https://img.shields.io/badge/STEMise-stemise.org-ffb347?style=for-the-badge&logoColor=white&labelColor=0a0e12" alt="STEMise"/></a>
</p>

<img width="100%" src="assets/h-about.svg" alt="About" />

<table>
<tr>
<td width="60%" valign="top">

I'm a student and builder from São Paulo. I start from a problem, never from a tool, and I like problems where being wrong has a cost: money that must reach a family, a lesson a kid must finish, a financial system that must not break.

My work asks three questions:

1. **Can learning be free and still feel like a game?** → STEMise
2. **When exactly does a financial system fail, and can I prove it?** → stablecoin stress-testing
3. **Can technology reach people the market ignores?** → Talky, Raízes do Futuro

The banner above is not decoration. It is the output of my own simulator: same shock, one parameter changed, and a stable system tips into collapse.

</td>
<td width="40%" valign="top">

```yaml
name: Alessandro Haber
from: São Paulo, Brazil
status: applying to U.S. universities
works_on:
  - education technology
  - financial-system resilience
  - accessibility & social impact
method: question → model → build → test
languages: [Portuguese, English]
```

</td>
</tr>
</table>

<img width="100%" src="assets/h-cases.svg" alt="Case files: problem, build, proof" />

<br/>

<a href="https://github.com/ale-haber/stemise-edtech"><img width="100%" src="assets/case-1-stemise.svg" alt="Case file 01. STEMise, free STEM learning people finish. Problem: STEM learning is expensive and static. Build: a free community-built platform, a gamified design system in React, TypeScript and Tailwind, on Supabase and Netlify. Proof: live at stemise.org, team repo with 100+ commits." /></a>

<details>
<summary><b>More on STEMise</b></summary>
<br/>

STEMise is shifting from an organization that produces STEM content to a platform the community builds together: a free hybrid of Khan Academy and Duolingo, where every lesson has an interactive layer.

- **Design system:** "tactile" components (buttons that compress like physical keys), React + TypeScript + Tailwind + shadcn/Radix
- **Site:** Supabase for data, Netlify for deploys, Cloudflare Turnstile against bots, architecture diagram and onboarding for new volunteers
- **Links:** [platform](https://github.com/ale-haber/stemise-edtech) · [website](https://github.com/ale-haber/stemise-website) · [stemise.org](https://stemise.org)

<!-- EDIT: add one honest line about your role here, e.g. "My role: ..." -->

</details>

<br/>

<a href="https://github.com/ale-haber/stablecoin-simulator"><img width="100%" src="assets/case-2-stablecoin.svg" alt="Case file 02. Finding where stablecoins collapse. Problem: designs are defended with assumptions, not evidence. Build: a five-variable dynamical model and a plug-in stress-testing toolkit. Proof: a bifurcation at demand elasticity 3.0, where every tested shock collapses above it and none below." /></a>

<details>
<summary><b>More on the stablecoin research</b></summary>
<br/>

Two connected repositories. The **simulator** asks a research question: *under what conditions is collapse inevitable, regardless of parameter tuning?* The **toolkit** turns the idea into something an operator can run on their own design.

- **Model:** five coupled state variables (supply, price, collateral, liquidity, demand) with reflexive feedback (a depeg crashes collateral, falling liquidity deepens the depeg, panic cuts demand). Experiments: collateral shock, liquidity crisis, Monte Carlo, phase-space and sensitivity notebooks.
- **Finding:** at demand elasticity ≥ 3.0 every tested shock (-30%, -50%, -70%) ends in collapse; below 3.0 none do.
- **Toolkit (SRT):** five independent plug-in layers (flow, mechanism, market, scenario, evaluation). One YAML file defines one run; a CLI produces deterministic or Monte Carlo results, saved config, metrics, time series and a pass/fail verdict. Tested for config, metrics, scenarios, CLI and reproducibility.
- **Links:** [stablecoin-simulator](https://github.com/ale-haber/stablecoin-simulator) · [stablecoin-resilience-toolkit](https://github.com/ale-haber/stablecoin-resilience-toolkit)

```mermaid
flowchart LR
    F["Flow<br/>mint / redeem / swap"] --> M["Mechanism<br/>fees, caps, breakers"]
    M --> K["Market<br/>price impact"]
    S["Scenario<br/>liquidity drain, shocks"] --> K
    K --> E["Evaluation<br/>metrics + verdict"]
```

<!-- EDIT: add one honest line about your role here -->

</details>

<br/>

<a href="https://github.com/ale-haber/raizes-do-futuro-mvp"><img width="100%" src="assets/case-3-raizes.svg" alt="Case file 03. Raízes do Futuro, transparent family payouts. Problem: a recycling program must pay families monthly with proof to donors and no crypto jargon. Build: a 2-of-3 multisig vault on Solana, a real-pegged stablecoin and a mobile app with PIN and Pix cash-out. Proof: an end-to-end prototype for UNICEF Brasil's Youth Challenge Blockchain." /></a>

<details>
<summary><b>More on Raízes do Futuro</b></summary>
<br/>

The trust lives in the system, not in one organization. Collection is validated, revenue is split by rule (60 / 25 / 15), and money leaves the vault only when two of three independent signers agree: a social institute, an environmental verifier and a community representative.

- **Family app:** mobile-first, 4-digit PIN (five wrong tries lock the device), no seed phrase, no crypto vocabulary, Pix cash-out
- **Chain of records:** every step (validation, proposal, signatures, release) links to the previous one and can be audited in an explorer
- **On-chain:** Solidity contract and Solana devnet scripts that anchor decisions and reports
- **Link:** [raizes-do-futuro-mvp](https://github.com/ale-haber/raizes-do-futuro-mvp)

<!-- EDIT: add one honest line about your role in the team here -->

</details>

<br/>

<img width="100%" src="assets/h-index.svg" alt="Selected projects" />

<br/>

| Project | The problem I attacked | The technical answer |
|---|---|---|
| [**stablecoin-simulator**](https://github.com/ale-haber/stablecoin-simulator) | Can a stablecoin be saved by parameter tuning, or is collapse structural? | Coupled 5-variable dynamics, Monte Carlo, phase-space and sensitivity analysis. Found a collapse threshold at elasticity 3.0 |
| [**stablecoin-resilience-toolkit**](https://github.com/ale-haber/stablecoin-resilience-toolkit) | Operators cannot stress-test a design before putting capital in | Five-layer plug-in framework, YAML configs, CLI, reproducible reports |
| [**ECC**](https://github.com/ale-haber/ECC) | How do the classic attacks on the elliptic-curve discrete log (the hard problem behind ECC) scale in practice? | Experiment harness comparing brute force, baby-step giant-step, Pollard's rho and kangaroo on six prime-field curves. BSGS followed the expected √n scaling (about 1.9·√n) |
| [**Talky**](https://github.com/ale-haber/Talky-full-app) · [demo](https://talky-full-app-production.up.railway.app/) | Speech therapy can cost over $1,000/month, while 1 in 14 US children has a speech impediment | Open-source gamified web app with phoneme-level pronunciation scoring (goodness-of-pronunciation model plus forced alignment) and adaptive lessons. React, Flask, MongoDB, Three.js |
| [**STEMise platform**](https://github.com/ale-haber/stemise-edtech) | Static, paid STEM learning | Gamified design system and community-written interactive lessons |
| [**STEMise website**](https://github.com/ale-haber/stemise-website) · [live](https://stemise.org) | A non-profit run by changing volunteers needs a site that survives handoffs | React + Supabase + Netlify, bot protection, architecture docs and onboarding |
| [**Raízes do Futuro**](https://github.com/ale-haber/raizes-do-futuro-mvp) | Pay vulnerable families with full transparency and no crypto complexity | 2-of-3 multisig vault, auditable transaction chain, mobile app with Pix cash-out |

<br/>

<img width="100%" src="assets/timeline.svg" alt="Timeline of seven projects from October 2025 to July 2026, colored by theme" />

<br/>

<img width="100%" src="assets/h-stack.svg" alt="Instruments" />

<img width="100%" src="assets/stack.svg" alt="Modeling: dynamical systems, Monte Carlo, NumPy, SciPy, Jupyter. Build: Python, TypeScript, React, Flask, Tailwind, Docker, pytest. Ship: Supabase, MongoDB, Netlify, Railway, GitHub Actions. Crypto: Solana, multisig, Solidity, elliptic curves." />

<br/>

<img width="100%" src="assets/h-contact.svg" alt="Contact" />

<a href="https://www.linkedin.com/in/alehaber/"><img width="100%" src="assets/footer.svg" alt="Applying to U.S. universities. I model the problem first, then build the solution. Connect on LinkedIn." /></a>
