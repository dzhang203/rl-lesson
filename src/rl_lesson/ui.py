"""Shared visual grammar for the workshop. No model state lives here."""

from html import escape
import marimo as mo
import numpy as np

colors = ["#079782", "#db6934", "#8275cf", "#4285bf", "#a48a1a"]


def header(n, title, minutes):
    return mo.Html(f"""<section style="background:#112e39;color:white;padding:22px 26px;border-radius:16px;border-left:7px solid #50d4b7">
    <div style="font:600 12px monospace;color:#88e8ce;letter-spacing:1px">WORKSHOP ECONOMICS　 /　{n:02} OF 14　 ·　{minutes} MIN</div>
    <div style="font:bold clamp(22px,4vw,32px)/1.2 system-ui;margin:12px 0">{escape(title)}</div>
    <div style="display:flex;gap:4px">{"".join(f'<span style="height:4px;flex:1;background:{"#58cfb4" if j < n else "#365361"}"></span>' for j in range(14))}</div></section>""")


def metrics(**items):
    return mo.Html(
        '<div style="display:flex;flex-wrap:wrap;gap:10px">'
        + "".join(
            f'<div style="flex:1;min-width:120px;background:#12847510;border:1px solid #12847542;padding:12px;border-radius:10px"><div style="font-size:13px">{k.replace("_", " ")}</div><strong style="font:600 22px monospace">{escape(str(v))}</strong></div>'
            for k, v in items.items()
        )
        + "</div>"
    )


def table(head, rows, selected=-1):
    def row(r, focus=False):
        return (
            '<tr style="background:'
            + ("#07978225" if focus else "transparent")
            + '">'
            + "".join(
                f'<td style="text-align:{"right" if i else "left"};padding:7px 10px;border-bottom:1px solid #879ea54a">{escape(str(x))}</td>'
                for i, x in enumerate(r)
            )
            + "</tr>"
        )

    return mo.Html(
        '<div style="overflow:auto"><table style="width:100%;font-variant-numeric:tabular-nums;white-space:nowrap"><thead style="font-weight:bold">'
        + row(head)
        + "</thead><tbody>"
        + "".join(row(r, i == selected) for i, r in enumerate(rows))
        + "</tbody></table></div>"
    )


def lines(x, series, xlabel, ylabel, at=None):
    """Small inline SVG with an optional inspection cursor and hover values."""
    x = np.asarray(x)
    lo, hi = np.min(list(series.values())), np.max(list(series.values()))
    pad = max((hi - lo) * 0.08, 0.001)
    lo, hi = max(0, lo - pad) if lo >= 0 else lo - pad, hi + pad

    def tick(v):
        if abs(v) >= 1000:
            return f"{v / 1000:.3g}k"
        return f"{v:.4g}"

    def X(t):
        return 75 + 580 * (t - x.min()) / max(1e-10, np.ptp(x))

    def Y(v):
        return 190 - 170 * (v - lo) / (hi - lo)

    svg = f'<svg viewBox="0 0 680 237" style="width:100%;min-width:490px;font:13px system-ui" role="img" aria-label="{escape(ylabel)} by {escape(xlabel)}">'
    for t in np.linspace(lo, hi, 5):
        svg += f'<path d="M75 {Y(t)}h580" stroke="currentColor" opacity=".14"/><text x="67" y="{Y(t) + 4}" text-anchor="end" fill="currentColor">{tick(t)}</text>'
    for t in x[np.unique(np.linspace(0, len(x) - 1, 5).round().astype(int))]:
        svg += f'<text x="{X(t)}" y="209" text-anchor="middle" fill="currentColor">{tick(t)}</text>'
    svg += f'<text x="365" y="232" text-anchor="middle" fill="currentColor">{escape(xlabel)}</text>'
    if at is not None:
        svg += f'<path d="M{X(at)} 15v175" stroke="currentColor" stroke-dasharray="4 4"/>'
    legend = ""
    for c, (name, values) in zip(colors, series.items(), strict=False):
        legend += f'<span style="margin-right:18px;white-space:nowrap"><b style="color:{c}">━━</b> {escape(name)}</span>'
        pts = list(zip(x, values, strict=True))
        path = " ".join(f"{X(t):.2f},{Y(v):.2f}" for t, v in pts)
        svg += f'<polyline points="{path}" stroke="{c}" stroke-width="3" fill="none"/>'
        for t, v in pts:
            radius = 5 if at is not None and np.isclose(t, at) else 4 if len(x) < 16 else 1.5
            svg += f'<circle cx="{X(t)}" cy="{Y(v)}" r="{radius}" fill="{c}"><title>{escape(name)} · {t:.3g} → {v:.4g}</title></circle>'
    return mo.Html(
        f'<div style="padding:12px;border:1px solid #879ea555;border-radius:12px"><b>{escape(ylabel)}</b><div style="font-size:13px">{legend}</div><div style="overflow:auto">{svg}</svg></div></div>'
    )


def controls(spec):
    items = {}
    for key, label, *args in spec:
        if isinstance(args[0], list):
            items[key] = mo.ui.radio(args[0], value=args[0][0], inline=True, label=label)
        else:
            items[key] = mo.ui.slider(
                *args, show_value=True, full_width=True, label=label, debounce=True
            )
    return mo.ui.dictionary(items)


def stack(*items):
    return mo.vstack([mo.md(i) if isinstance(i, str) else i for i in items], gap=1)
