"""Deterministic intent-weighted retrieval for Daily Brew's small JSON KB."""

import json
import re
from dataclasses import dataclass
from pathlib import Path

KB_DIR = Path(__file__).resolve().parents[1] / "kb"


@dataclass(frozen=True)
class Match:
    id: str
    topic: str
    text: str
    raw: str
    score: int


def normalize(question: str) -> str:
    if not isinstance(question, str) or not question.strip():
        raise ValueError("Question must be non-empty text.")
    return " ".join(re.findall(r"[^\W_]+", question.casefold()))


def contains(text: str, pattern: str) -> bool:
    return bool(re.search(rf"\b(?:{pattern})\b", text))


def medical(text: str) -> bool:
    """Check normalized text before any order shortcut."""
    return contains(
        text,
        r"pregnan\w*|expecting a baby|breastfeed\w*|nursing|heart|cardiac|bp|"
        r"blood pressure|hypertension|meds?|medicat\w*|medicin\w*|pills?|drugs?|"
        r"antibiotics?|prescription|doctor|medical|health\w*|diagnos\w*|illness|"
        r"diabet\w*|allerg\w*|anxiety|insomnia|palpitations?|kidney|liver|"
        r"acidity|reflux|migraine|side effects?|safe(?:ty)?|dosage|treatment|"
        r"blood thinners?|antidepressants?|dawa\w*|garbh\w*|sehat|dil|"
        r"asthma|thyroid|pcos|chest pain|cancer|ulcers?|gastritis|"
        r"blood sugar|arrhythmia|lactat\w*|fertility|surgery|symptoms?|"
        r"how much (?:coffee|caffeine) (?:can|should) i"
    )


# An intent is required. Product names alone cannot establish relevance.
SIGNALS = {
    "storage": r"store[ds]?|storing|storage|shelf life|fresh\w*|"
               r"refrigerat\w*|airtight|expiry|expire\w*|khol\w*|chale\w*|rakh\w*",
    "caffeine": r"caffein\w*|caffiene|mg",
    "offers-and-discounts": r"offers?|discounts?|coupon\w*|promo\w*|deals?",
    "payment-methods": r"payments?|pay|upi|cards?|cod|cash|net banking",
    "order-cancellation": r"cancel\w*|call off",
    "damaged-or-incorrect-products": r"damag\w*|broken|broke|leak\w*|wrong|"
                                    r"incorrect|cracked|replacement|toot\w*|tut\w*",
    "refunds": r"refund\w*|money back|pais[ae] (?:wa?pas|waapas|vapas)|reimburse\w*",
    "customer-support": r"support|human|agent|contact|complaint",
}


def intent_weights(text: str) -> dict[str, int]:
    weights = {topic: 6 for topic, pattern in SIGNALS.items()
               if contains(text, pattern)}
    if medical(text):
        weights["health-safety"] = 100

    instant = contains(text, "instant")
    beans = contains(text, "beans?")
    cold = contains(text, "cold brew|classic|bottles?")
    if contains(text, r"make|prepare|preparation|recipe|steep\w*|ratio|"
                      r"brewing|brew at home|how (?:do i|to) brew|bana\w*"):
        if instant:
            weights["instant-coffee-preparation"] = 8
        if cold or (not instant and contains(text, r"coffee|brew\w*|steep\w*")):
            weights["brewing"] = 8
    if contains(text, r"serve[ds]?|serving|ice|milk|ready to drink|sugar"):
        topic = "instant-coffee-preparation" if instant else "cold-brew-serving"
        weights[topic] = 6
    storage = contains(text, "fridge|kitne din|keep|lasts?|open(?:ed|ing)?")
    if storage and (cold or beans or instant or contains(text, "coffee")) and (
        "brewing" not in weights
    ):
        weights["storage"] = 7

    shipping = contains(text, r"shipping|delivery|deliver|postage|courier")
    charges = contains(text, r"charges?|fees?|free|costs?|price|how much|kitna")
    if shipping and charges:
        weights["shipping-charges"] = 8
    if (cold or instant or beans) and (
        contains(text, r"price\w*|pricing|mrp|pack\w*|kitne ka|daam|how expensive")
        or (not shipping and contains(text, "costs?|kitna|how much is|how much are"))
    ):
        if cold:
            weights["cold-brew-pricing"] = 8
        if instant or beans:
            weights["beans-and-instant-coffee"] = 8

    order = shipping or contains(text, r"orders?|ship|shipment|parcel|dispatch\w*")
    if order and contains(text, r"track\w*|status|delay(?:ed)?|late|where|kahan|"
                               r"arrival|when|how long|time|days|kitne din|kab|policy"):
        weights["orders"] = 7
    if not weights:
        weights["customer-support"] = 1
    return weights


def retrieve(question: str) -> list[Match]:
    """Rank by intent, then bounded topic and body overlap, then stable ID."""
    text = normalize(question)
    weights = intent_weights(text)
    terms = set(text.split()) - set("a i the to of in on my is and or for how".split())
    if not KB_DIR.is_dir():
        raise FileNotFoundError(f"Missing knowledge base: {KB_DIR}")
    paths = sorted(KB_DIR.glob("*.json"))
    if not paths:
        raise ValueError("No knowledge base JSON files.")

    matches = []
    for path in paths:
        with path.open(encoding="utf-8", newline="") as source:
            raw = source.read()
        entry = json.loads(raw)
        if not isinstance(entry, dict) or any(
            not isinstance(entry.get(key), str) or not entry[key].strip()
            for key in ("id", "topic", "text")
        ):
            raise ValueError(f"Invalid knowledge base entry: {path}")
        topic = entry["topic"]
        if topic in weights:
            score = weights[topic]
            score += 2 * min(2, len(terms.intersection(normalize(topic).split())))
            score += min(3, len(terms.intersection(normalize(entry["text"]).split())))
            matches.append(Match(entry["id"], topic, entry["text"], raw, score))
    if "health-safety" in weights and not any(m.id == "kb-003" for m in matches):
        raise ValueError("Missing medical safety entry kb-003.")
    return sorted(matches, key=lambda m: (-m.score, m.id))[:3]
