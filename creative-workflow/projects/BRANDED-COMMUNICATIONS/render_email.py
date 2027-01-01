"""Offline deterministic email renderer. No network, Gmail or publication operations."""
import argparse, json, html, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BRANDS = {"BAOBAB": {"heading": "font-family:Georgia,'Times New Roman',serif;margin:32px 0 13px;padding:0 0 10px;border-bottom:1px solid #D5B9AB;font-size:19px;line-height:1.35;color:#44261C;font-weight:normal", "strong":"#44261C"}, "MSL-PRO": {"heading":"font-family:Montserrat,Arial,Helvetica,sans-serif;margin:32px 0 13px;padding:0 0 10px;border-bottom:1px solid #D4AF37;font-size:18px;line-height:1.35;color:#F2F2F2;font-weight:700", "strong":"#F2F2F2"}}
TOKEN = re.compile(r"\{\{|\}\}")

def safe(s):
    if not isinstance(s, str) or not s.strip() or TOKEN.search(s):
        raise ValueError("Empty, invalid or unresolved template content")
    return html.escape(s, quote=True)

def render(data):
    brand = data["brand"]
    if brand not in BRANDS:
        raise ValueError("Unknown brand")
    b = BRANDS[brand]
    template = (ROOT / "brands" / brand / "email-master.html").read_text()
    parts, plain = [], []
    if not data["blocks"]:
        raise ValueError("Email requires body blocks")
    for block in data["blocks"]:
        kind = block["type"]
        if kind in ("paragraph", "heading", "strong"):
            raw = block["text"]
            text = safe(raw).replace("\n", "<br>")
            plain.append(raw)
            if kind == "heading":
                parts.append(f'<h2 style="{b["heading"]}">{text}</h2>')
            elif kind == "strong":
                parts.append(f'<p style="margin:0 0 17px"><strong style="color:{b["strong"]}">{text}</strong></p>')
            else:
                parts.append(f'<p style="margin:0 0 17px">{text}</p>')
        elif kind in ("list", "ordered_list"):
            items = block["items"]
            if not items:
                raise ValueError("Empty list")
            tag = "ol" if kind == "ordered_list" else "ul"
            parts.append(f'<{tag} style="margin:0 0 22px;padding-left:24px">' + "".join(f'<li style="margin-bottom:7px;padding-left:2px">{safe(x)}</li>' for x in items) + f'</{tag}>')
            plain.append("\n".join(f"{i+1}. {x}" if tag == "ol" else f"- {x}" for i,x in enumerate(items)))
        else:
            raise ValueError("Unsupported block type")
    values = {key.upper():safe(data[key]) for key in ("masthead","headline","subtitle")}
    values["BODY_HTML"] = "".join(parts)
    for key,value in values.items():
        token = "{{" + key + "}}"
        if template.count(token) != 1:
            raise ValueError("Missing or repeated master placeholder")
        template = template.replace(token,value)
    if TOKEN.search(template):
        raise ValueError("Unresolved template token")
    return template, "\n\n".join(plain) + "\n"

if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--html", required=True, type=Path)
    parser.add_argument("--text", required=True, type=Path)
    args=parser.parse_args()
    h,t=render(json.loads(args.input.read_text()))
    args.html.write_text(h)
    args.text.write_text(t)
