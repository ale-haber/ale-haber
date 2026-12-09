"""Builds the profile README images, each in a light and a dark version.

  python scripts/build.py --repos <folder with stablecoin-simulator and stablecoin-resilience-toolkit> --icons <folder of simple-icons SVGs + si.json>

- header:   name, role, and a quiet rotating line of what I work on
- figures:  real output of the two stablecoin projects, re-run here (matplotlib, drawn in on load)
- buttons:  the stack as logo buttons (official Simple Icons marks), per project and in full
"""
import argparse, io, json, re, sys
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'assets'
OUT.mkdir(exist_ok=True)

THEMES = {
    'light': dict(bg='#ffffff', fg='#1f2328', mute='#59636e', faint='#d1d9e0', soft='#f6f8fa', red='#e5342a', grid='#eaeef2'),
    'dark': dict(bg='#0d1117', fg='#f0f6fc', mute='#9198a1', faint='#3d444d', soft='#151b23', red='#ff5a4e', grid='#21262d'),
}
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"
REDUCE = '@media (prefers-reduced-motion: reduce) { * { animation: none !important; opacity: 1 !important; transform: none !important; } }'


def write(name, theme, doc):
    (OUT / f'{name}-{theme}.svg').write_text(doc, encoding='utf-8')


def text(x, y, s, size, fill, weight=400, mono=False, anchor='start', extra=''):
    return (f'<text x="{x}" y="{y}" font-family="{MONO if mono else SANS}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{escape(s)}</text>')


# ───────────────────────── header ─────────────────────────
FOCUS = ['stablecoin risk models', 'Solana smart contracts', 'fine-tuned medical language models', 'post-quantum cryptography']


def header():
    W, H = 1000, 196
    n, per = len(FOCUS), 3.2
    for theme, c in THEMES.items():
        lines = ''.join(f'<g class="rot" style="animation-delay:{i * per:.1f}s">' + text(0, 160, f, 24, c['fg'], 600) + '</g>'
                        for i, f in enumerate(FOCUS))
        doc = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Alessandro Haber. Builder from São Paulo working on AI, blockchain and the math under them.">
<style>
  .rot {{ opacity: 0; animation: rot {n * per:.1f}s ease-in-out infinite; }}
  @keyframes rot {{ 0% {{ opacity: 0; transform: translateY(8px); }} 4% {{ opacity: 1; transform: none; }} {100 / n - 4:.1f}% {{ opacity: 1; transform: none; }} {100 / n:.1f}% {{ opacity: 0; transform: translateY(-8px); }} 100% {{ opacity: 0; }} }}
  {REDUCE}
</style>
{text(0, 24, 'SÃO PAULO, BRAZIL', 12.5, c['mute'], 600, extra='letter-spacing="1.6"')}
{text(-3, 84, 'Alessandro Haber', 54, c['fg'], 700, extra='letter-spacing="-1.5"')}
{text(0, 122, 'Builder working on AI, blockchain and the math under them. Right now:', 18, c['mute'])}
<rect x="0" y="140" width="3" height="26" rx="1.5" fill="{c['red']}"/>
<g transform="translate(16 0)">{lines}</g>
</svg>'''
        write('header', theme, doc)


# ───────────────────────── buttons ─────────────────────────
def load_icons(folder):
    folder = Path(folder)
    data = json.loads((folder / 'si.json').read_text(encoding='utf-8'))
    data = data['icons'] if isinstance(data, dict) else data
    meta = {(i.get('slug') or re.sub(r'[^a-z0-9]', '', i['title'].lower())): i for i in data}
    icons = {}
    for f in folder.glob('*.svg'):
        m = re.search(r'<path d="([^"]+)"', f.read_text(encoding='utf-8'))
        if m and f.stem in meta:
            icons[f.stem] = dict(path=m.group(1), hex='#' + meta[f.stem]['hex'], title=meta[f.stem]['title'])
    return icons


def lum(hexc):
    r, g, b = (int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def button_row(items, icons, c, x0, y, delay0=0.0, h=36):
    """One row of logo buttons; returns the svg and the x where the row ends."""
    out, x = [], x0
    for k, (slug, label) in enumerate(items):
        ic = icons[slug]
        col = ic['hex']
        # very dark marks (Rust, NumPy, Ultralytics) take the text color so they read in dark mode
        if lum(col) < 0.2:
            col = c['fg']
        w = 48 + len(label) * 8.1
        d = delay0 + k * 0.07
        out.append(f'''<g class="b" style="animation-delay:{d:.2f}s"><g class="lift" style="animation-delay:{1.6 + d * 2:.2f}s">
  <rect x="{x:.1f}" y="{y + .5}" width="{w:.1f}" height="{h}" rx="9" fill="{c['soft']}" stroke="{c['faint']}"/>
  <svg x="{x + 12:.1f}" y="{y + .5 + (h - 17) / 2:.1f}" width="17" height="17" viewBox="0 0 24 24"><path d="{ic['path']}" fill="{col}"/></svg>
  {text(round(x + 37, 1), round(y + .5 + h / 2 + 4.6, 1), label, 13.5, c['fg'], 500)}
</g></g>''')
        x += w + 8
    return '\n'.join(out), x


BTN_CSS = '''
  .b { opacity: 0; animation: rise .55s cubic-bezier(.2,.7,.2,1) forwards; }
  .lift { animation: lift 7s ease-in-out infinite; }
  @keyframes rise { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: none; } }
  @keyframes lift { 0%, 8%, 100% { transform: none; } 4% { transform: translateY(-3px); } }'''


def buttons(name, items, icons):
    for theme, c in THEMES.items():
        row, end = button_row(items, icons, c, 1, 2)
        w = int(end) + 2
        write(name, theme, f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="42" viewBox="0 0 {w} 42" role="img" aria-label="{escape(', '.join(l for _, l in items))}">
<style>{BTN_CSS}
  {REDUCE}</style>
{row}
</svg>''')


def stack(groups, icons):
    W = 1000
    for theme, c in THEMES.items():
        out, y, d = [], 4, 0.0
        for label, items in groups:
            out.append(text(0, y + 24, label, 14, c['mute'], 500))
            row, _ = button_row(items, icons, c, 170, y, d)
            out.append(row)
            d += len(items) * 0.07
            y += 50
        H = y - 4
        write('stack', theme, f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Stack, grouped by layer">
<style>{BTN_CSS}
  {REDUCE}</style>
{''.join(out)}
</svg>''')


# ───────────────────────── figures (real runs) ─────────────────────────
def figures(repos):
    import numpy as np
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt

    repos = Path(repos)
    # 1 · formal simulator: price after a −50% collateral shock, for each demand elasticity
    sys.path.insert(0, str(repos / 'stablecoin-simulator'))
    from model.parameters import SystemParameters
    from experiments.collateral_shock import run_collateral_shock_experiment
    # long-run price (steps 250-400) for a fine sweep of demand elasticity: a bifurcation diagram
    eps = np.round(np.arange(0.1, 5.0001, 0.01), 2)
    bif_x, bif_y, bif_ok, settled = [], [], [], []
    for e in eps:
        r = run_collateral_shock_experiment(-0.5, 100, SystemParameters(demand_elasticity=float(e)), 400)
        tail = np.unique(np.round(np.asarray(r.price)[250:], 3))  # distinct long-run states only
        ok = bool(np.all(np.abs(tail - 1) < 0.05))
        bif_x.append(np.full(tail.size, e))
        bif_y.append(tail)
        bif_ok.append(np.full(tail.size, ok))
        settled.append(ok)
    bif_x, bif_y, bif_ok = np.concatenate(bif_x), np.concatenate(bif_y), np.concatenate(bif_ok)
    # the stable window: elasticities whose long-run price stays within 5% of the peg
    oks = [i for i, ok in enumerate(settled) if ok]
    lo_e, hi_e = float(eps[oks[0]]), float(eps[oks[-1]])
    crit = (lo_e, hi_e)
    sys.path.pop(0)

    # 2 · resilience toolkit: 200 Monte Carlo runs of the liquidity-shock scenario
    sys.path.insert(0, str(repos / 'stablecoin-resilience-toolkit'))
    from srt.config.loader import load_config
    from srt.engine.simulator import Simulator
    cfg = load_config(repos / 'stablecoin-resilience-toolkit' / 'configs' / 'liquidity_shock.yaml')
    mc = Simulator(cfg).run_monte_carlo(200)
    P = np.vstack([np.asarray(r.series['price']) for r in mc.runs])
    sc = cfg.scenario
    shock = (sc.start_step, sc.start_step + sc.duration_steps)
    stats = dict(runs=len(mc.runs), failure_probability=getattr(mc.aggregate, 'failure_probability', None),
                 shock_steps=list(shock), worst_low=float(P.min()), median_low=float(np.median(P.min(axis=1))),
                 stable_window=list(crit), sweep_points=int(eps.size))
    (ROOT / 'scripts' / 'figures.json').write_text(json.dumps(stats, indent=2), encoding='utf-8')

    plt.rcParams.update({'svg.fonttype': 'path', 'font.family': ['Segoe UI', 'DejaVu Sans'], 'font.size': 11})

    def style(ax, c):
        ax.set_facecolor(c['bg'])
        for s in ('top', 'right'):
            ax.spines[s].set_visible(False)
        for s in ('left', 'bottom'):
            ax.spines[s].set_color(c['faint'])
        ax.tick_params(colors=c['mute'], length=0, pad=8)
        ax.grid(axis='y', color=c['grid'], lw=0.8)
        ax.set_axisbelow(True)

    for theme, c in THEMES.items():
        fig, ax = plt.subplots(figsize=(10, 4.2), dpi=100)
        fig.patch.set_facecolor(c['bg'])
        style(ax, c)
        ax.axvspan(lo_e, hi_e, color=c['fg'], alpha=.035, lw=0)
        ax.scatter(bif_x[bif_ok], bif_y[bif_ok], s=2, color=c['fg'], lw=0).set_gid('pts-ok')
        ax.scatter(bif_x[~bif_ok], bif_y[~bif_ok], s=1.4, color=c['red'], lw=0, alpha=.6).set_gid('pts-hot')
        for v in (lo_e, hi_e):
            ax.axvline(v, color=c['mute'], lw=0.9, ls=(0, (3, 4)))
        ax.text((lo_e + hi_e) / 2, 1.13, f'stable window  ε ≈ {lo_e:.2f} – {hi_e:.2f}', color=c['fg'], fontsize=10.5, fontweight='bold', ha='center')
        ax.text(3.6, 0.62, 'peg lost', color=c['red'], fontsize=10.5, fontweight='bold', ha='center')
        ax.axhline(1.0, color=c['faint'], lw=0.8)
        ax.text(4.95, 1.03, 'peg $1.00', color=c['mute'], fontsize=10, ha='right')
        ax.set_xlim(0, 5.0)
        ax.set_ylim(-0.03, 1.22)
        ax.set_xlabel('demand elasticity ε', color=c['mute'])
        ax.set_ylabel('long-run price', color=c['mute'])
        fig.tight_layout()
        save_animated(fig, f'fig-bifurcation-{theme}.svg', 'pts-')
        plt.close(fig)

        fig, ax = plt.subplots(figsize=(10, 4.2), dpi=100)
        fig.patch.set_facecolor(c['bg'])
        style(ax, c)
        x = np.arange(P.shape[1])
        p05, p50, p95 = np.percentile(P, [5, 50, 95], axis=0)
        k = np.ones(10) / 10  # 10-minute rolling mean, so the band reads as a shape and not as tick noise
        sm = lambda v: np.convolve(np.pad(v, (5, 4), mode='edge'), k, mode='valid')
        p05, p50, p95 = sm(p05), sm(p50), sm(p95)
        ax.axvspan(*shock, color=c['red'], alpha=.07, lw=0)
        ax.fill_between(x, p05, p95, color=c['fg'], alpha=.10, lw=0)
        ln, = ax.plot(x, p50, color=c['fg'], lw=1.8)
        ln.set_gid('line-median')
        ax.axhline(1.0, color=c['mute'], lw=0.8, ls=(0, (3, 4)))
        lo, hi = ax.get_ylim()
        ax.text(shock[0] + 4, hi - (hi - lo) * .06, 'liquidity shock', color=c['red'], fontsize=10)
        ax.set_xlim(0, x[-1])
        ax.set_xlabel('minutes', color=c['mute'])
        ax.set_ylabel('price', color=c['mute'])
        ax.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=c['fg'], alpha=.12), ln],
                  labels=['p5 – p95 of 200 runs', 'median (10-min rolling)'], frameon=False, labelcolor=c['mute'], loc='lower right')
        fig.tight_layout()
        save_animated(fig, f'fig-montecarlo-{theme}.svg', 'line-median')
        plt.close(fig)
    return stats


def save_animated(fig, name, gid_prefix):
    """Save as SVG and draw the tagged lines in on load."""
    buf = io.StringIO()
    fig.savefig(buf, format='svg', facecolor=fig.get_facecolor())
    s = buf.getvalue()
    css = f'''<style>
  g[id^="{gid_prefix}"] path {{ stroke-dasharray: 3000; stroke-dashoffset: 3000; animation: draw 2.6s cubic-bezier(.6,0,.2,1) .2s forwards; }}
  g[id^="pts-"] {{ opacity: 0; animation: fade 1.2s ease .2s forwards; }}
  g[id="pts-hot"] {{ animation-delay: 1s; }}
  @keyframes fade {{ to {{ opacity: 1; }} }}
  @keyframes draw {{ to {{ stroke-dashoffset: 0; }} }}
  {REDUCE}
</style>'''
    s = s.replace('<defs>', css + '\n <defs>', 1)
    (OUT / name).write_text(s, encoding='utf-8')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--repos', required=True)
    ap.add_argument('--icons', required=True)
    a = ap.parse_args()
    icons = load_icons(a.icons)
    P = lambda *s: [(x, icons[x]['title']) for x in s]
    header()
    buttons('btn-stablecoin', P('python', 'numpy', 'scipy', 'jupyter', 'pytest'), icons)
    buttons('btn-raizes', P('rust', 'solana', 'typescript', 'figma'), icons)
    buttons('btn-codethecure', P('python', 'pytorch', 'googlecolab'), icons)
    buttons('btn-talky', P('pytorch', 'fastapi', 'react', 'mongodb'), icons)
    buttons('btn-semantify', P('n8n', 'make'), icons)
    stack([
        ('Chains & money', P('solana', 'rust', 'openzeppelin', 'pix')),
        ('Simulation', P('python', 'numpy', 'scipy', 'jupyter', 'pytest')),
        ('Machine learning', P('pytorch', 'opencv', 'ultralytics', 'googlecolab')),
        ('Product', P('typescript', 'react', 'astro', 'fastapi', 'supabase', 'tailwindcss', 'figma')),
    ], icons)
    print(json.dumps(figures(a.repos)))
