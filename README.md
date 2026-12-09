<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img width="100%" src="assets/header-light.svg" alt="Alessandro Haber. Builder from São Paulo working on AI, blockchain and the math under them.">
</picture>

[Portfolio](https://www.alessandrohaber.com.br) · [LinkedIn](https://www.linkedin.com/in/alehaber/) · [Research](https://www.alessandrohaber.com.br/research) · [Profile for AI agents](https://www.alessandrohaber.com.br/llms-full.txt)

I build systems for people with little margin for error: money they can verify, AI answers they can check. I'm COO of [Spark Founders](https://www.alessandrohaber.com.br/work/spark), I research post-quantum cryptography under the guidance of UNICAMP researchers, and in 2025 I interned in the stablecoins sector at Headline, a venture capital firm.

<br>

## Featured · when does a stablecoin break?

Two projects on the same question, from both ends: a mathematical model of why pegs fail, and a tool an operator can run before deploying capital.

### [Formal simulator for algorithmic stablecoins](https://github.com/ale-haber/stablecoin-simulator)

A coupled dynamical system in five state variables: supply, price, collateral, liquidity and demand. Mint/burn feedback, price discovery with liquidity friction, and a demand response that can turn on itself. The question it answers: *under what conditions is collapse inevitable, whatever the parameters?*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/fig-bifurcation-dark.svg">
  <img width="100%" src="assets/fig-bifurcation-light.svg" alt="Bifurcation diagram: long-run price after a 50% collateral shock against demand elasticity. The peg holds below the critical elasticity and breaks above it.">
</picture>

<sub>Bifurcation diagram, re-run from the model for this page: the long-run price after a −50% collateral shock, for 491 values of demand elasticity. The system only settles back on the peg inside a window of demand elasticity; outside it, on either side, the mint/burn loop can no longer hold the peg. In the repo's Monte Carlo grid (n = 30 per cell), ε ≥ 3.0 collapsed under every shock tested: −30%, −50% and −70%.</sub>

<img height="40" src="assets/btn-stablecoin-light.svg#gh-light-mode-only" alt="Python, NumPy, SciPy, Jupyter, pytest"><img height="40" src="assets/btn-stablecoin-dark.svg#gh-dark-mode-only" alt="Python, NumPy, SciPy, Jupyter, pytest">

### [Stablecoin Resilience Toolkit](https://github.com/ale-haber/stablecoin-resilience-toolkit)

Stress testing for teams that run stablecoin systems: is it stable under stress, where does it fail, which parameters matter, and what are the safe limits. Five independent plug-in layers (**flow → mechanism → market → scenario → evaluation**), one YAML file per simulation, and a seed tree that makes every run reproducible, enforced by the test suite.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/fig-montecarlo-dark.svg">
  <img width="100%" src="assets/fig-montecarlo-light.svg" alt="200 Monte Carlo runs of a one-hour liquidity shock: the median price and the 5th to 95th percentile band.">
</picture>

<sub>200 Monte Carlo runs of the toolkit's high-severity liquidity-shock scenario, re-run for this page (percentiles smoothed over 10 minutes). Every run breaches the 5% failure threshold; the median run bottoms out at $0.85.</sub>

```bash
python -m srt.run     --config configs/liquidity_shock.yaml --montecarlo 200
python -m srt.compare --baseline configs/base.yaml --variant configs/variant.yaml --montecarlo 200
```

<br>

## Systems

### [Raízes do Futuro](https://github.com/ale-haber/raizes-do-futuro-mvp) · blockchain
Pays island families for the beach waste they collect, and funds their children's school with part of every sale. I built the Solana smart contracts that split each sale and need several approvals before funds move (a 2-of-3 multisig vault), with payouts in a real-pegged stablecoin to a family wallet that needs no seed phrase.

**1st of 200+ teams, UNICEF Youth Challenge Blockchain · 1 of 14 global winners, imaGen Ventures**

<img height="40" src="assets/btn-raizes-light.svg#gh-light-mode-only" alt="Rust, Solana, TypeScript, Figma"><img height="40" src="assets/btn-raizes-dark.svg#gh-dark-mode-only" alt="Rust, Solana, TypeScript, Figma">

### [CodeTheCure](https://codethecure.app) · machine learning
A free AI that explains cancer care in plain language and cites the research behind every answer. I trained its model: filtered 19,704 medical questions down to 1,895 real cancer cases and fine-tuned MedGemma 4B with a QLoRA adapter, small enough to run on one GPU.

**0.95 recall on the studies it cites, across 10,000+ PubMed papers**

<img height="40" src="assets/btn-codethecure-light.svg#gh-light-mode-only" alt="Python, PyTorch, Google Colab"><img height="40" src="assets/btn-codethecure-dark.svg#gh-dark-mode-only" alt="Python, PyTorch, Google Colab">

### [Talky](https://github.com/ale-haber/Talky-full-app) · speech
Speech therapy as a game. I built the part that listens: it splits each word into phonemes, scores each one with Goodness of Pronunciation on Wav2Vec2, and targets each child's weakest sounds in the next lesson.

**Scores pronunciation in under half a second**

<img height="40" src="assets/btn-talky-light.svg#gh-light-mode-only" alt="PyTorch, FastAPI, React, MongoDB"><img height="40" src="assets/btn-talky-dark.svg#gh-dark-mode-only" alt="PyTorch, FastAPI, React, MongoDB">

### [Semantify](https://www.alessandrohaber.com.br/work/semantify) · AI reliability
Semantic regression testing for AI: it warns a team when its AI's answers stop meaning what they used to. I led a 5-person international team and built the drift-detection engine: embedding baselines, scheduled checks, and alerts through Slack and webhooks.

**Global finalist, AI Entrepreneurship Contest 2026**

<img height="40" src="assets/btn-semantify-light.svg#gh-light-mode-only" alt="n8n, Make"><img height="40" src="assets/btn-semantify-dark.svg#gh-dark-mode-only" alt="n8n, Make">

Also: [STEMise](https://github.com/ale-haber/stemise-edtech) · [PlanEJA](https://www.alessandrohaber.com.br/work/planeja) · [Revent](https://www.alessandrohaber.com.br/work/revent) · [TELLSCOPE](https://www.alessandrohaber.com.br/work/tellscope)

<br>

## Research

| Work | Where | Status |
|---|---|---|
| Post-quantum cryptography | LASCA, UNICAMP · under the guidance of Dr. Julio López | In progress |
| The Geometry and Algebra of secp256k1 | IB Extended Essay in Mathematics | Sole author |
| [Elliptic-curve discrete log experiments](https://github.com/ale-haber/ECC) | Brute force, baby-step/giant-step, Pollard's rho and kangaroo on six curves | Code |
| Multiple Coulomb scattering in composite materials | CERN Beamline for Schools 2026 · team leader | Top 50 of 712 |
| Double-glazing thickness and the rate of cooling | Journal of Emerging Investigators | Accepted |

<br>

## Stack

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg">
  <img width="100%" src="assets/stack-light.svg" alt="Stack. Chains and money: Solana, Rust, OpenZeppelin, Pix. Simulation: Python, NumPy, SciPy, Jupyter, pytest. Machine learning: PyTorch, OpenCV, Ultralytics, Google Colab. Product: TypeScript, React, Astro, FastAPI, Supabase, Tailwind CSS, Figma.">
</picture>

<br>

<sub>Figures are generated by [`scripts/build.py`](scripts/build.py), which re-runs both stablecoin models. Logos from [Simple Icons](https://simpleicons.org).</sub>
