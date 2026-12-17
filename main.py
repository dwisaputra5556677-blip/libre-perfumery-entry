import os

ENTRY = """Inspired-by Libre Kitchen Perfume (one 10 g bottle, original blend)
Ingredients (grams): lavender oil 0.8; mandarin oil 0.5; blackcurrant bud absolute 0.2; petitgrain oil 0.3; orange blossom absolute 0.4; jasmine absolute 0.3; vanilla extract oil 0.4; cedarwood oil 0.3; ambrette seed oil 0.2; fractionated coconut oil 6.6.
Steps: 1) Weigh the absolutes and oils into a clean dark glass bottle. 2) Add the coconut oil, cap, and roll gently to blend. 3) Rest in a cool dark cupboard 7-14 days, rolling once daily; the lavender-citrus top settles into a floral, musky vanilla base.
Safety: patch-test one drop inside the elbow and wait 24 hours before wearing; stop if irritation occurs."""

def validate(entry):
    assert 1 <= len(entry) <= 800, "gate 1-800 chars"
    assert "grams" in entry and "patch-test" in entry

validate(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
print(len(ENTRY))
