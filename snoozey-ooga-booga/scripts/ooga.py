#!/usr/bin/env python3
"""Check an explainer for plain words and build it into a one-page picture. Standard library only.

  ooga.py check topic.json
  ooga.py make topic.json -o page.html
"""
import argparse, base64, html, json, pathlib, re, sys

ASSETS = pathlib.Path(__file__).resolve().parent.parent / "assets"
LEVELS = {"ooga": ("Ooga", "Brand new to this", 10),
          "booga": ("Booga", "Smart friend", 18),
          "chief": ("Chief", "You decide", 20)}
JARGON = ("api", "backend", "frontend", "server", "database", "latency", "bandwidth", "protocol", "endpoint",
          "webhook", "repository", "deploy", "deployment", "algorithm", "encryption", "authentication", "cache",
          "runtime", "framework", "infrastructure", "integration", "pipeline", "leverage", "utilize", "scalable",
          "optimize", "stakeholder", "synergy", "token", "parameter", "dns", "http", "sdk", "llm")


def sentences(text):
    return [s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s]


def check(spec):
    """Return (fixes, notes) as lists of strings."""
    fixes, notes = [], []
    if not isinstance(spec, dict) or not str(spec.get("topic", "")).strip():
        return ["The file needs a \"topic\"."], notes
    levels = spec.get("levels")
    if not isinstance(levels, dict) or not levels:
        return ["The file needs \"levels\" with at least one of: " + ", ".join(LEVELS)], notes
    for name, level in levels.items():
        if name not in LEVELS:
            fixes.append(f"Unknown level \"{name}\". Use ooga, booga or chief.")
            continue
        limit = LEVELS[name][2]
        needed = ["headline", "why", "breaks", "quiz", "answer"] + (["decide"] if name == "chief" else [])
        texts = []
        for key in needed:
            value = str(level.get(key, "")).strip()
            if not value:
                fixes.append(f"{name}: \"{key}\" is missing.")
            texts.append((key, value))
        steps = level.get("steps") or []
        if not 3 <= len(steps) <= 5:
            fixes.append(f"{name}: use 3 to 5 steps, not {len(steps)}.")
        for i, step in enumerate(steps, 1):
            for key in ("icon", "title", "text"):
                if not str(step.get(key, "")).strip():
                    fixes.append(f"{name}: step {i} has no \"{key}\".")
            texts.append((f"step {i}", str(step.get("text", ""))))
            texts.append((f"step {i} title", str(step.get("title", ""))))
        for where, text in texts:
            for sentence in sentences(text):
                count = len(sentence.split())
                if count > limit:
                    fixes.append(f"{name}, {where}: {count} words (limit {limit}): \"{sentence}\"")
            found = sorted({w for w in re.findall(r"[a-z]+", text.lower()) if w in JARGON})
            if found:
                notes.append(f"{name}, {where}: hard word ({', '.join(found)}). Swap it or explain it there.")
    return fixes, notes


def fonts():
    css = ""
    for weight in (400, 600, 800):
        file = ASSETS / f"inter-tight-latin-{weight}-v5.3.0.woff2"
        if file.exists():
            data = base64.b64encode(file.read_bytes()).decode()
            css += ("@font-face{font-family:'Inter Tight';font-weight:%d;font-display:swap;"
                    "src:url(data:font/woff2;base64,%s) format('woff2')}" % (weight, data))
    return css


CSS = """
:root{--cream:#f5f2f6;--line:#e1dbe8;--ink:#1b1830;--soft:#615c75;--violet:#7d6bea;--butter:#ffd27d;
--sky:linear-gradient(180deg,#ab9ef3 0%,#f0a8cf 58%,#ffbf86 100%)}
*{box-sizing:border-box}
body{margin:0;background:#fff;color:var(--ink);font:400 18px/1.5 'Inter Tight',system-ui,sans-serif;
-webkit-print-color-adjust:exact;print-color-adjust:exact}
main{max-width:1080px;margin:0 auto;padding:20px 16px 40px}
header{background:var(--sky);border-radius:24px;padding:28px clamp(20px,5vw,48px) 34px}
.topic{margin:0;font-weight:600}
h1{margin:14px 0 0;font-size:clamp(32px,5.4vw,58px);font-weight:800;line-height:1.04;letter-spacing:-.035em;
max-width:17em;text-wrap:balance}
input[name=level]{position:absolute;opacity:0;pointer-events:none}
nav{display:flex;gap:8px;margin:4px 0 14px;flex-wrap:wrap}
nav label{cursor:pointer;flex:1 1 150px;border:2px solid var(--line);border-radius:14px;padding:10px 14px;
font-weight:800;line-height:1.2}
nav label small{display:block;font-weight:400;font-size:14px;color:var(--soft)}
section{display:none}
ol{list-style:none;margin:22px 0;padding:0;display:grid;gap:30px;grid-template-columns:repeat(var(--n),minmax(0,1fr))}
li{position:relative;background:var(--cream);border-radius:18px;padding:20px 18px;animation:up .5s both;
animation-delay:calc(var(--i)*90ms)}
li:not(:last-child)::after{content:'\\2192';position:absolute;right:-24px;top:42px;color:var(--violet);font-weight:800}
.icon{font-size:54px;line-height:1.1}
h2{font-size:21px;line-height:1.15;margin:12px 0 6px;letter-spacing:-.02em}
li p{margin:0;font-size:16px}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.box{border-radius:18px;padding:18px 20px;background:var(--cream)}
.box h3{margin:0 0 4px;font-size:15px;color:var(--violet)}
.box p{margin:0}
.decide{background:var(--ink);color:#fff;margin-bottom:14px}
.decide h3{color:var(--butter)}
details{margin-top:14px;border:2px solid var(--line);border-radius:18px;padding:16px 20px}
summary{cursor:pointer;font-weight:600}
details p{margin:10px 0 0}
footer{margin-top:28px;display:flex;justify-content:space-between;align-items:baseline;gap:12px;color:var(--soft);font-size:14px}
.mark{font-size:24px;font-weight:600;letter-spacing:-.055em;color:var(--ink)}
.mark i{font-style:normal;display:inline-block;color:var(--butter);text-shadow:0 .06em 0 var(--ink);transform:rotate(-6deg)}
@keyframes up{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
@media (max-width:800px){ol{grid-template-columns:1fr}.pair{grid-template-columns:1fr}
li:not(:last-child)::after{content:'\\2193';right:auto;left:34px;top:auto;bottom:-29px}}
@media (prefers-reduced-motion:reduce){li{animation:none}}
@media print{nav,details summary{display:none}li{animation:none}}
"""


def render(spec):
    e = lambda value: html.escape(str(value))
    names = [n for n in LEVELS if n in spec["levels"]]
    first = spec.get("start") if spec.get("start") in names else names[0]
    radios, labels, sections, rules = "", "", "", ""
    for name in names:
        label, who, _ = LEVELS[name]
        level = spec["levels"][name]
        radios += f'<input type="radio" name="level" id="{name}"{" checked" if name == first else ""}>'
        labels += f'<label for="{name}">{label}<small>{who}</small></label>'
        steps = "".join(
            f'<li style="--i:{i}"><div class="icon" aria-hidden="true">{e(s["icon"])}</div>'
            f'<h2>{e(s["title"])}</h2><p>{e(s["text"])}</p></li>' for i, s in enumerate(level["steps"]))
        decide = (f'<div class="box decide"><h3>Your call</h3><p>{e(level["decide"])}</p></div>'
                  if level.get("decide") else "")
        sections += (
            f'<section class="{name}"><header><p class="topic">{e(spec["topic"])}</p>'
            f'<h1>{e(level["headline"])}</h1></header><ol style="--n:{len(level["steps"])}">{steps}</ol>{decide}'
            f'<div class="pair"><div class="box"><h3>Why you care</h3><p>{e(level["why"])}</p></div>'
            f'<div class="box"><h3>Where the picture breaks</h3><p>{e(level["breaks"])}</p></div></div>'
            f'<details><summary>Got it? {e(level["quiz"])}</summary><p>{e(level["answer"])}</p></details></section>')
        rules += (f"#{name}:checked~section.{name}{{display:block}}"
                  f"#{name}:checked~nav label[for={name}]{{border-color:var(--ink);background:var(--butter)}}"
                  f"#{name}:checked~nav label[for={name}] small{{color:var(--ink)}}"
                  f"#{name}:focus-visible~nav label[for={name}]{{outline:3px solid var(--violet)}}")
    nav = f"<nav>{labels}</nav>" if len(names) > 1 else ""
    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>{e(spec["topic"])}</title><style>{fonts()}{CSS}{rules}</style></head><body><main>'
        f'{radios}{nav}{sections}'
        '<footer><span class="mark">snoo<i>z</i>ey</span><span>Ooga Booga</span></footer>'
        '</main></body></html>')


def main(argv=None):
    parser = argparse.ArgumentParser(description="Snoozey Ooga Booga")
    parser.add_argument("command", choices=["check", "make"])
    parser.add_argument("spec", type=pathlib.Path)
    parser.add_argument("-o", "--out", type=pathlib.Path)
    args = parser.parse_args(argv)
    try:
        spec = json.loads(args.spec.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        print(f"FIX  Cannot read {args.spec}: {error}")
        return 1
    fixes, notes = check(spec)
    for line in fixes:
        print("FIX ", line)
    for line in notes:
        print("NOTE", line)
    if fixes:
        return 1
    if args.command == "make":
        out = args.out or args.spec.with_suffix(".html")
        out.write_text(render(spec), encoding="utf-8")
        print("Made", out)
    else:
        print("Plain words check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
