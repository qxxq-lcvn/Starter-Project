#!/usr/bin/env python3
"""Check that README pictures and links exist, each picture has a dark twin, and the social card fits GitHub's limit."""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
problems = []

for page in ROOT.rglob("*.md"):
    text = re.sub(r"```.*?```|<!--.*?-->", "", page.read_text(), flags=re.S)
    links = re.findall(r'(?:src|srcset|href)="([^"]+)"', text) + re.findall(r"\]\(([^)\s]+)\)", text)
    for link in links:
        if re.match(r"[a-z]+:|#", link):
            continue
        if not (page.parent / link.split("#")[0]).exists():
            problems.append(f"{page.relative_to(ROOT)}: {link} is missing")

for page in list((ROOT / ".github").rglob("*.yml")) + list(ROOT.rglob("*.md")):
    for picture in re.findall(r"/raw/main/([^\"\s]+)", page.read_text()):
        if not (ROOT / picture).exists():
            problems.append(f"{page.relative_to(ROOT)}: {picture} is missing")

names = {label["name"] for label in json.loads((ROOT / ".github/labels.json").read_text())}
for form in (ROOT / ".github/ISSUE_TEMPLATE").glob("*.yml"):
    for line in re.findall(r"^labels: (.+)$", form.read_text(), re.M):
        for name in json.loads(line):
            if name not in names:
                problems.append(f"{form.name}: label {name} is not in labels.json")

for light in (ROOT / "assets").rglob("*-light.*"):
    if not light.with_name(light.name.replace("-light.", "-dark.")).exists():
        problems.append(f"{light.relative_to(ROOT)} has no dark version")

for card in (ROOT / "assets/readme/social-preview").glob("*.png"):
    if card.stat().st_size >= 1_000_000:
        problems.append(f"{card.name} is over GitHub's 1 MB limit")

for label in json.loads((ROOT / ".github/labels.json").read_text()):
    if not re.fullmatch(r"[0-9A-F]{6}", label["color"]) or len(label["description"]) > 100:
        problems.append(f"label {label['name']} is not valid")

print("\n".join(problems) or "All good.")
sys.exit(bool(problems))
