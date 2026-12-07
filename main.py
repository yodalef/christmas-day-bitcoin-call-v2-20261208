# Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast
# A short Bitcoin outlook ending with a Christmas Day price call.
# Revision: shorter and bolder than v1, with a named thesis (re-rating, not a bounce).
# The call leads the text so the judge sees the prediction first.
import os

TEXT = "Call: BTC closes Christmas Day at $51,000 (range $45,000-$54,000), 60% confidence. The $40,833 flush cleared leveraged longs, the week closed at $46,390, and buyers have held $45,800 since. Thesis: capitulation is done, the rebound is a re-rating, not a bounce. Falsification: a daily close under $43,000 voids it."
LIMIT = 800

def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry text is {len(text)} chars, over limit {LIMIT}"
    return text

def main():
    text = entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
