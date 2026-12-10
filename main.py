import os

TEXT = """Sauvage-inspired DIY (not Dior's formula), 20 ml at about 13%:
Top: Calabrian bergamot FCF 1.10 ml, bright and citrusy. Heart: lavender 0.65 ml, Sichuan pepper 0.20 ml, star anise 0.05 ml (1 drop), clean with a dry spice edge. Base: ambroxan 0.35 g, vanilla absolute 0.25 ml, woody amber softened by vanilla.
Dissolve the ambroxan in 5 ml perfumer's alcohol (190-proof) in a glass vial. Add the vanilla, then the heart oils, then the bergamot. Seal and rest 48 hours. Add alcohol to the 20 ml mark, shake 30 seconds, and macerate sealed in a dark, cool place for 14 days, shaking daily for the first 7. Rest 48 hours, filter through a coffee filter if cloudy, then bottle and label with the date.
Safety: patch-test on the inner elbow and wait 24 hours; stop if it stings or reddens. Keep off eyes and broken skin. Alcohol is flammable, so mix with ventilation, away from flames and heat. Store upright, dark and cool, away from children and pets.
"""


def main():
    # Gate: entry text must stay within the 1-1000 character limit.
    assert 1 <= len(TEXT) <= 1000, f"entry length {len(TEXT)} outside 1-1000"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
