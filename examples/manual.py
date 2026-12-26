"""A seven-token service manual. Run with Python 3.10+, using only the standard library."""

from itertools import product
from math import cos, exp, isclose, log, pi, sqrt
from typing import NamedTuple

VOCAB = ("PAD", "BOS", "P", "R1", "R2", "limit", "20", "30", "pages", "EOS")
ROW = "BOS P R2 limit 30 pages EOS".split()
SHORT = "BOS P EOS PAD PAD PAD PAD".split()
SIGN = {"R1": -1, "R2": 1, "20": -1, "30": 1}
BIAS = log(3) / 2


def softmax(scores):
    peak = max(scores)
    masses = [exp(score - peak) for score in scores]
    total = sum(masses)
    return [mass / total for mass in masses]


def kv(token, number_mass):
    # Only the first coordinate in each two-dimensional head is nonzero.
    mass = {"R1": 3, "R2": 3, "20": number_mass, "30": number_mass}.get(token, 1)
    return sqrt(2) * log(mass), 2 * SIGN.get(token, 0)


def attend(query, cache, angle=0):
    # For vectors initially on the first axis, only the relative angle enters the dot product.
    last = len(cache) - 1
    scores = [query * k * cos((j - last) * angle) / sqrt(2) for j, (k, _) in enumerate(cache)]
    weights = softmax(scores)
    value = sum(p * v for p, (_, v) in zip(weights, cache))
    return weights, value


def heads(prefix, number_mass=1, angle=0):
    cache = [kv(token, number_mass) for token in prefix]
    # The second head is a uniform control. Both heads read the same keys and values.
    weights, a = attend(int(prefix[-1] == "limit"), cache, angle)
    _, control = attend(0, cache, angle)
    return weights, a, control


def readout(a, w):
    # The eight zero logits remain in the softmax denominator, including PAD.
    logits = {"30": BIAS + w * a, "20": BIAS - w * a}
    return dict(zip(VOCAB, softmax([logits.get(token, 0) for token in VOCAB])))


class Term(NamedTuple):
    column: int
    feature: float
    loss: float
    gradient: float


def loss_terms(row, w, first_column=1):
    """Keep the original column when masking out targets in a right-padded sequence."""
    for t, target in enumerate(row[1:], start=1):
        if t < first_column or target == "PAD":
            continue
        _, a, _ = heads(row[:t])
        p = readout(a, w)
        slope = int(target == "30") - int(target == "20")
        yield Term(t, a, -log(p[target]), a * (p["30"] - p["20"] - slope))


def mean_terms(row, w, first_column=1):
    terms = list(loss_terms(row, w, first_column))
    n = len(terms)
    if not n:
        raise ValueError("A token mean requires at least one scored target")
    return sum(t.loss for t in terms) / n, sum(t.gradient for t in terms) / n


def prefix_length(old, new):
    for i, (a, b) in enumerate(zip(old, new)):
        if a != b:
            return i
    return min(len(old), len(new))


def predict(revision, notices, number_mass):
    prefix = ["BOS", "P", revision, *notices, "limit"]
    _, a, _ = heads(prefix, number_mass)
    if isclose(a, 0, abs_tol=1e-12):
        return "tie"
    return "30" if a > 0 else "20"


def demo():
    w = BIAS
    print("Input IDs  ", [VOCAB.index(t) for t in ROW[:-1]])
    print("Target IDs ", [VOCAB.index(t) for t in ROW[1:]])
    weights, a, control = heads(ROW[:4])
    print("Column 4 weights", [round(x, 6) for x in weights])
    print(f"Head outputs {a:.3f}, {control:.3f}")
    assert all(isclose(x, y / 6) for x, y in zip(weights, [1, 1, 3, 1]))
    assert isclose(a, 1) and isclose(control, 0.5)

    rotated = heads(ROW[:4], angle=pi / 2)[1]
    assert isclose(rotated, 0.5)
    print(f"Quarter turn per position: first head {rotated:.3f}")

    p = readout(a, w)
    pair = p["30"] / (p["20"] + p["30"])
    # Python's stable sort retains the vocabulary's ID order for exact ties.
    top_two = sorted(VOCAB, key=p.get, reverse=True)[:2]
    assert top_two == ["30", "PAD"]
    print("Top two by score, then ID:", top_two)
    print(f"P(30) full {p['30']:.3f}, among two numbers {pair:.3f}")
    assert isclose(p["30"], 0.25) and isclose(pair, 0.75)

    full = list(loss_terms(ROW, w))
    number_loss, gradient = full[3].loss, full[3].gradient
    print("Column  Target  Head A  Loss     Gradient")
    for t, a_t, loss, grad in full:
        print(f"{t:6}  {ROW[t]:6}  {a_t:6.4f}  {loss:.4f}  {grad:+.4f}")
    step = -0.12 * gradient
    print(f"Number loss {number_loss:.6f}, gradient {gradient:.6f}, step {step:+.3f}")
    assert isclose(number_loss, log(4)) and isclose(gradient, -5 / 6)
    eps = 1e-5
    for first in [1, 4]:
        loss, grad = mean_terms(ROW, w, first)
        plus, minus = (mean_terms(ROW, w + h, first)[0] for h in [eps, -eps])
        assert isclose(grad, (plus - minus) / (2 * eps), abs_tol=1e-9)
        print(f"Columns {first}-6: mean loss {loss:.6f}, mean gradient {grad:.6f}")

    short = list(loss_terms(SHORT, w))
    pooled = sum(term.gradient for term in full + short) / (len(full) + len(short))
    rank_mean = (mean_terms(ROW, w)[1] + mean_terms(SHORT, w)[1]) / 2
    print(f"Two ranks: token mean {pooled:.6f}, mean of means {rank_mean:.6f}")
    assert (len(full), len(short)) == (6, 2) and isclose(pooled, 1.5 * rank_mean)

    changed = "BOS P R2 limit 20 pages EOS".split()
    old = "BOS P R1 limit 20 pages EOS".split()
    assert prefix_length(ROW, changed) == 4 and prefix_length(ROW, old) == 2
    cache = [kv(t, 1) for t in ROW[:4]] + [kv(t, 1) for t in changed[4:6]]
    fresh, stale = heads(changed[:6])[1], heads(ROW[:6])[1]
    assert isclose(attend(0, cache)[1], fresh) and isclose(stale, 2 / 3) and fresh == 0
    print(f"After 'pages': stale from R2/30 {stale:.6f}, rebuilt for R2/20 {fresh:.6f}")

    updated = readout(a, w + step)
    gain = log(updated["30"] / updated["20"]) - log(p["30"] / p["20"])
    assert isclose(gain, 0.2)
    print(f"One-token log-odds gain {gain:.3f}, preference probability {1/(1+exp(-gain)):.6f}")

    # Negative log likelihood under the reference minus that under the new policy.
    def log_ratios(row):
        reference = loss_terms(row, w, 4)
        policy = loss_terms(row, w + step, 4)
        return [r.loss - p.loss for r, p in zip(reference, policy, strict=True)]

    yes, no = log_ratios(ROW), log_ratios(changed)
    margin = sum(yes) - sum(no)
    assert isclose(yes[0] - no[0], gain) and round(margin, 4) == 0.1803
    print("Full response contributions", [round(x - y, 4) for x, y in zip(yes, no)])
    print(f"Full response margin {margin:.6f}")

    coverage = 1 - (1 - pair) ** 3
    majority = pair**3 + 3 * pair**2 * (1 - pair)
    print(f"Three binary draws: coverage {coverage:.6f}, majority {majority:.6f}")
    assert isclose(coverage, 63 / 64) and isclose(majority, 54 / 64)

    print("Revision  Authoritative notice  mass=1  mass=5")
    for revision, number in product(["R1", "R2"], ["20", "30"]):
        weak, strong = (predict(revision, [number], m) for m in [1, 5])
        print(f"{revision:8}  {number:20}  {weak:6}  {strong}")
        assert weak == {"R1": "20", "R2": "30"}[revision] and strong == number
        if weak != strong:
            assert predict(revision, [number], 3) == "tie"
    # The verified notice says 20. Its role is lost when we serialize the two bare numbers.
    distracted = predict("R2", ["20", "30"], 5)
    print(f"Notice 20 with distractor 30: prediction {distracted}")
    swapped = predict("R2", ["30", "20"], 5)
    assert distracted == swapped == "30"

    print("Degrees    20 then 30    30 then 20")
    for degrees in [0, 15, 30, 60, 90]:
        first, second = order_scores(degrees)
        print(f"{degrees:7}  {first:+12.6f}  {second:+12.6f}")
    assert all(x > 0 for x in order_scores(15))
    left, right = order_scores(30)
    assert left > 0 > right


def order_scores(degrees):
    """Scores in the closing figure of Chapter 17, with numeric mass five before rotation."""
    angle = degrees * pi / 180
    return tuple(
        heads(["BOS", "P", "R2", *order, "limit"], number_mass=5, angle=angle)[1]
        for order in [("20", "30"), ("30", "20")]
    )


if __name__ == "__main__":
    demo()
