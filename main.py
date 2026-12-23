import os

ENTRY = """Kitchen-Table Santal (inspired by Santal 33) - 100g batch
You need a 0.1g scale, amber glass bottle, pipettes.
Perfumer's alcohol (or 190-proof ethanol): 80.0g
Sandalwood fragrance oil/accord: 8.0g
Cedarwood oil: 3.0g
Ambroxan 10% in DPG: 3.0g
Iris/orris accord: 2.0g
Papyrus accord: 1.5g
Leather accord: 1.0g
Violet accord: 1.0g
Cardamom oil: 0.5g
Total: 100.0g
1) Weigh alcohol into bottle. Add sandalwood, cedar, ambroxan, papyrus and leather; swirl. Add iris and violet, then cardamom last. Cap and shake 30 seconds.
2) Macerate/cure in a cool, dark cupboard 4-6 weeks: shake daily for week 1, then weekly. The cardamom spark softens into creamy sandalwood and dry cedar, powdery iris/violet, papyrus-leather and warm musky ambrox.
3) Rest 3 days, coffee-filter if cloudy, pour into a spray bottle.
Patch test first: spray inner elbow, wait 24 hours; stop if itching/redness. Avoid eyes, broken skin and flames; keep from children. Check each supplier's skin-safe/IFRA limit before use.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
