"""Generate the 5 ad creatives as HTML (1080x1350, Instagram/Facebook feed).

Run:  python3 build.py   then   node render.js
Edit the copy in CREATIVES below and re-run both to update the PNGs.
"""
from pathlib import Path

HERE = Path(__file__).parent

THEMES = {
    # bg, text, muted, accent, photo fade colour
    "ivory": dict(bg="#f2ece2", ink="#1c1813", muted="#5d5448", gold="#9a7433", line="rgba(28,24,19,.18)"),
    "cream": dict(bg="#eee5d6", ink="#1f1a14", muted="#5f5447", gold="#8f6a2c", line="rgba(31,26,20,.18)"),
    "night": dict(bg="#0f0e0d", ink="#f4efe6", muted="#b9b0a2", gold="#cfa85d", line="rgba(244,239,230,.2)"),
}

CREATIVES = [
    dict(
        slug="01-titan-baraat", photo="titan.jpg", theme="ivory", y=0, brand="dark",
        kicker="The Final Touch · Baraat Edition",
        headline="Suit pehan liya.<br><em>Khushboo kahan hai?</em>",
        sub="TITAN · Leather, ambergris and pine resin. Made for the entrance.",
        price="Rs 1,999", was="Rs 3,999", off="50% OFF",
    ),
    dict(
        slug="02-derwaish-nikkah", photo="derwaish.jpg", theme="cream", y=95, brand="dark",
        kicker="For Nikkah · Jumma · Family",
        headline="Sukoon ki<br><em>khushboo.</em>",
        sub="DERWAISH · Oud, sandalwood and musk, lifted by Sicilian bergamot.",
        price="Rs 2,999", was="Rs 4,999", off="40% OFF",
    ),
    dict(
        slug="03-dynamic-office", photo="dynamic.jpg", theme="night", y=345, brand="light",
        kicker="9 to 5 · And After",
        headline="Walk in fresh.<br><em>Walk out remembered.</em>",
        sub="DYNAMIC · Bergamot, lavender and Sichuan pepper on warm ambroxan.",
        price="Rs 2,100", was="Rs 3,500", off="40% OFF",
    ),
    dict(
        slug="04-365-everyday", photo="365.jpg", theme="night", y=245, brand="light",
        kicker="Your Everyday Signature",
        headline="One scent.<br><em>365 days.</em>",
        sub="365 · Citrus and spice, then iris, leather and cacao.",
        price="Rs 3,599", was="Rs 5,999", off="40% OFF",
    ),
    dict(
        slug="05-signature-gift", photo="signature.jpg", theme="night", y=100, brand="dark",
        kicker="Wedding Season Gifting",
        headline="The gift he'll<br><em>actually wear.</em>",
        sub="SIGNATURE · Spicy, woody, smoky, a little sweet. Our most premium scent.",
        price="Rs 3,900", was="Rs 6,500", off="40% OFF",
    ),
]

FONTS = """
@font-face{font-family:Cormorant;src:url(fonts/CormorantGaramond-500-normal.ttf);font-weight:500}
@font-face{font-family:Cormorant;src:url(fonts/CormorantGaramond-600-normal.ttf);font-weight:600}
@font-face{font-family:Cormorant;src:url(fonts/CormorantGaramond-500-italic.ttf);font-weight:500;font-style:italic}
@font-face{font-family:Jost;src:url(fonts/Jost-400-normal.ttf);font-weight:400}
@font-face{font-family:Jost;src:url(fonts/Jost-500-normal.ttf);font-weight:500}
@font-face{font-family:Jost;src:url(fonts/Jost-600-normal.ttf);font-weight:600}
"""

TEMPLATE = """<!doctype html><html><head><meta charset="utf-8"><style>{fonts}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;background:{bg};overflow:hidden}}
.ad{{position:relative;width:1080px;height:1350px;background:{bg};color:{ink};font-family:Jost,sans-serif}}
.photo{{position:absolute;inset:0 0 auto 0;height:960px;background:url(photos/{photo}) center -{y}px/1080px auto no-repeat}}
.fade{{position:absolute;left:0;right:0;top:720px;height:245px;background:linear-gradient(to bottom,{bg}00,{bg})}}
.brand{{position:absolute;top:56px;left:64px;right:64px;display:flex;justify-content:space-between;align-items:center;
  font:600 22px/1 Jost;letter-spacing:.42em;color:{brand};text-shadow:0 1px 12px {shadow}}}
.brand small{{font:500 17px/1 Jost;letter-spacing:.24em;opacity:.9}}
.copy{{position:absolute;left:72px;right:72px;bottom:64px}}
.kicker{{font:600 20px/1 Jost;letter-spacing:.3em;text-transform:uppercase;color:{gold};display:flex;align-items:center;gap:18px}}
.kicker:before{{content:"";width:44px;height:2px;background:{gold}}}
h1{{font:600 88px/1.0 Cormorant;margin:22px 0 18px;letter-spacing:-.01em}}
h1 em{{font-style:italic;font-weight:500;color:{gold}}}
.sub{{font:400 27px/1.4 Jost;color:{muted};max-width:900px}}
.row{{margin-top:30px;padding-top:28px;border-top:1px solid {line};display:flex;align-items:center;justify-content:space-between}}
.price{{display:flex;align-items:baseline;gap:18px}}
.now{{font:600 58px/1 Cormorant}}
.was{{font:400 26px/1 Jost;color:{muted};text-decoration:line-through}}
.off{{font:600 18px/1 Jost;letter-spacing:.16em;color:{bg};background:{gold};padding:9px 12px 8px;border-radius:3px}}
.cta{{font:600 22px/1 Jost;letter-spacing:.2em;text-transform:uppercase;border:2px solid {ink};padding:20px 28px 18px;border-radius:2px}}
</style></head><body><div class="ad">
<div class="photo"></div><div class="fade"></div>
<div class="brand"><span>ARVENTO</span><small>EAU DE PARFUM · 50 ML</small></div>
<div class="copy">
  <div class="kicker">{kicker}</div>
  <h1>{headline}</h1>
  <p class="sub">{sub}</p>
  <div class="row">
    <div class="price"><span class="now">{price}</span><span class="was">{was}</span><span class="off">{off}</span></div>
    <div class="cta">Shop arvento.pk</div>
  </div>
</div></div></body></html>"""


def main():
    for c in CREATIVES:
        t = THEMES[c["theme"]]
        light_text = c["brand"] == "light"
        html = TEMPLATE.format(
            fonts=FONTS, **t, **{k: v for k, v in c.items() if k not in ("slug", "theme", "brand")},
            brand="#f4efe6" if light_text else "#1c1813",
            shadow="rgba(0,0,0,.55)" if light_text else "rgba(255,255,255,.7)",
        )
        (HERE / f"{c['slug']}.html").write_text(html, encoding="utf-8")
        print("wrote", c["slug"])


if __name__ == "__main__":
    main()
