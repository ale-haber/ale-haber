<img width="100%" src="assets/hero.svg" alt="Alessandro Haber. I build and stress-test systems in education, finance and accessibility. Student and developer, São Paulo, Brazil." />

<p>
  <a href="https://www.linkedin.com/in/alehaber/"><img src="https://img.shields.io/badge/LinkedIn-alehaber-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
  <a href="https://stemise.org"><img src="https://img.shields.io/badge/STEMise-stemise.org-0f172a?style=flat-square" alt="STEMise"/></a>
</p>

## About

I'm a student and developer from São Paulo, Brazil. I start from a problem rather than a tool, and I'm drawn to problems where being wrong has a real cost: money that must reach a family, a lesson a student has to finish, a financial system that must not fail.

My work follows one method: **question → model → build → test.**

| | |
|---|---|
| **Focus** | Education technology · Financial-system resilience · Accessibility and social impact |
| **Currently** | Applying to U.S. universities |
| **Languages** | Portuguese, English |
| **Technical base** | Python, TypeScript, React, simulation and modeling |

## Featured projects

| Project | Domain | What it does | Stack |
|---|---|---|---|
| [**STEMise**](#1-stemise-free-community-built-stem-education) | Education | A free, community-built STEM learning platform with interactive lessons | TypeScript, React, Supabase |
| [**Stablecoin stress-testing**](#2-stablecoin-stress-testing) | Financial research | A dynamical model and a toolkit that find where stablecoin designs collapse | Python, NumPy, SciPy |
| [**Raízes do Futuro**](#3-raízes-do-futuro-transparent-payouts-for-families) | Social impact | A transparent payout system for families, built for a UNICEF Brasil challenge | React, Solana, Solidity |

---

### 1. STEMise: free, community-built STEM education

| | |
|---|---|
| **Problem** | STEM learning is expensive and static. Students drop out of plain pages of text, and good lessons written by real contributors never reach scale. |
| **Approach** | Turn STEMise from an organization that produces content into a platform the community builds together: a free hybrid of Khan Academy and Duolingo, where every lesson has an interactive layer. |
| **Solution** | A gamified design system (React, TypeScript, Tailwind, shadcn/Radix) with components that give physical press feedback. The site runs on Supabase and Netlify, with Cloudflare Turnstile against bots, and includes an architecture diagram and onboarding for new volunteer developers. |
| **Result** | Live at [stemise.org](https://stemise.org). The team repository has 100+ commits from 3 contributors. |

<!-- EDIT: add a row "| **My role** | one honest sentence |" to the table above -->

```mermaid
flowchart LR
    A["Contributors<br/>(STEAM Hackathon)"] --> B["Lessons"]
    B --> C["Interactive<br/>layer"]
    C --> D["Learners<br/>(free)"]
```

**Repositories:** [stemise-edtech](https://github.com/ale-haber/stemise-edtech) (platform) · [stemise-website](https://github.com/ale-haber/stemise-website) (site)

---

### 2. Stablecoin stress-testing

| | |
|---|---|
| **Problem** | Stablecoin designs are defended with assumptions, not evidence. TerraUSD showed how quickly a hidden feedback loop can break a peg, and why tuning parameters afterwards does not fix it. |
| **Approach** | Two connected pieces. Research asks: *under what conditions is collapse inevitable?* Engineering lets an operator stress-test their own design before committing capital. |
| **Solution** | **Simulator:** five coupled variables (supply, price, collateral, liquidity, demand) with reflexive feedback. Collateral-shock, liquidity-crisis and Monte Carlo experiments, plus phase-space and sensitivity notebooks. **Toolkit:** a five-layer plug-in framework. One YAML file defines one run, and a CLI produces deterministic or Monte Carlo results with saved config, metrics, time series and a pass/fail verdict. |
| **Result** | A bifurcation at demand elasticity 3.0: under the same shock, every tested case above it collapses (100%) and none below it does (0%). The toolkit has tests for configuration, metrics, scenarios, the CLI and reproducibility. |

<!-- EDIT: add a row "| **My role** | one honest sentence |" to the table above -->

<img width="100%" src="assets/fig-stablecoin.svg" alt="Figure 1. Simulated stablecoin price after an identical 40 percent collateral shock. With demand elasticity 0.5 and 1.0 the price holds near the peg, with 2.0 it oscillates but holds, with 3.0 it collapses below the 0.5 threshold." />

```mermaid
flowchart LR
    F["Flow<br/>mint, redeem, swap"] --> M["Mechanism<br/>fees, caps, breakers"]
    M --> K["Market<br/>price impact"]
    S["Scenario<br/>liquidity drain, shocks"] --> K
    K --> E["Evaluation<br/>metrics and verdict"]
```

**Repositories:** [stablecoin-simulator](https://github.com/ale-haber/stablecoin-simulator) (research model) · [stablecoin-resilience-toolkit](https://github.com/ale-haber/stablecoin-resilience-toolkit) (engineering toolkit)

---

### 3. Raízes do Futuro: transparent payouts for families

| | |
|---|---|
| **Problem** | A community recycling program wants to pay families a monthly bonus. Donors need proof the money goes where it should, while the families must never face crypto jargon, seed phrases or price swings. |
| **Approach** | Put the trust in the system, not in a single organization. Collection is validated, revenue is split by rule, and money moves only when independent parties agree. The family only sees "their account" in reais. |
| **Solution** | A 2-of-3 multisig vault on Solana whose signers are a social institute, an environmental verifier and a community representative. A stablecoin pegged 1:1 to the real, a 60/25/15 revenue split, and an auditable chain of linked transactions. A mobile-first family app with a 4-digit PIN (five wrong tries lock the device), no seed phrase, and Pix cash-out. A Solidity contract and devnet scripts anchor decisions and reports. |
| **Result** | A working end-to-end prototype, built for UNICEF Brasil's Youth Challenge Blockchain: collection, validation, report, revenue, vault, family account, Pix. |

<!-- EDIT: add a row "| **My role** | one honest sentence |" to the table above -->

```mermaid
flowchart LR
    A["Collection<br/>(photo proof)"] --> B["Validation"]
    B --> C["Proposal<br/>in vault"]
    C --> D["Signer 1"]
    C --> E["Signer 2"]
    D --> G{"2 of 3<br/>signed?"}
    E --> G
    G -->|yes| H["Release to<br/>family account"]
    H --> I["Pix cash-out"]
```

**Repository:** [raizes-do-futuro-mvp](https://github.com/ale-haber/raizes-do-futuro-mvp)

---

## Additional work

| Project | Problem | Approach |
|---|---|---|
| [**ECC**](https://github.com/ale-haber/ECC) | How do the classic attacks on the elliptic-curve discrete log (the hard problem behind ECC security) scale in practice? | Experiment harness and analysis in plain Python comparing brute force, baby-step giant-step, Pollard's rho and kangaroo on six prime-field curves. Baby-step giant-step follows the expected √n scaling (about 1.9·√n operations). |
| [**Talky**](https://github.com/ale-haber/Talky-full-app) ([demo](https://talky-full-app-production.up.railway.app/)) | Speech therapy can cost over $1,000 a month, while 1 in 14 US children has a speech impediment. | Open-source, gamified web app (React, Flask, MongoDB) with phoneme-level pronunciation scoring and lessons that adapt to a user's weakest sounds. Team project. |

## Technical skills

| Area | Tools and methods |
|---|---|
| Modeling and research | Dynamical systems, Monte Carlo simulation, sensitivity analysis, reproducible experiments, NumPy, SciPy, Jupyter |
| Software engineering | Python, TypeScript, React, Flask, Tailwind CSS, Docker, pytest, GitHub Actions |
| Data and infrastructure | Supabase, MongoDB, Netlify, Railway |
| Cryptography and finance | Multisig custody, stablecoin mechanics, Solana, Solidity, elliptic-curve algorithms |

## Contact

I'm applying to U.S. universities and happy to talk about any of these projects.

[**LinkedIn: linkedin.com/in/alehaber**](https://www.linkedin.com/in/alehaber/)
