"""Conservative order routing. Unknown words leave the request with Gemini."""

from services.retrieval import contains, medical, normalize

ORDER = r"orders?|parcel|package|shipment|delivery"
STATUS = (
    r"track(?:ing)?|status|where(?: s| is| are)|kaha[n]?|late|delayed?|"
    r"not (?:yet )?(?:arrived|received|delivered|here)|still waiting|"
    r"hasn t (?:arrived|been delivered)|haven t (?:received|got)|update|eta|"
    r"nahi aaya|nhi aaya"
)
TIMING = r"when|how long|kab|kitne din|eta|delivery date|arrival date"
# Even an otherwise valid status phrase must not swallow a second request.
ALLOWED = set("""
a an the i m me my our this that it you your please can could would will do what
has have hasn haven t is s are be been was for of on in to yet still now
already just so very really too here today yesterday days week weeks ago
check tell give help with find out get got placed number id no
order orders parcel package shipment delivery tracking track status where
late delayed delay waiting received arrived delivered shipped dispatched
update eta when how long arrive come reach deliver expect date not
service terrible awful horrible worst ridiculous angry frustrated upset
unacceptable disappointed bad why taking forever furious annoyed
longer than over past day since
mera meri mere mujhe humara ka ki ke hai hain ho hua hoga hogi kaha kahan
kab tak aayega ayega aayegi ayegi aaya nahi nhi abhi din kitne lagenge
batao bataye bataiye karo kar do karna kaise milega pahunchga
""".split())


def order_reply(question: str) -> str | None:
    """Only handle recognizable single-intent requests about existing orders."""
    text = normalize(question)
    if medical(text) or not contains(text, ORDER):
        return None
    if contains(text, r"order (?:number|id|no)(?! \d)") or text.startswith("if "):
        return None
    words = text.split()
    if any(word not in ALLOWED and not word.isdecimal() for word in words):
        return None
    existing = contains(text, r"my|our|mera|meri|mere|humara|placed|"
                              r"order (?:(?:number|id|no) )?\d+")
    timing = contains(text, TIMING)
    status = contains(text, STATUS) or (
        contains(text, "shipped|dispatched") and
        (text.startswith(("has ", "was ", "is ")) or question.strip().endswith("?"))
    )
    if not existing and text not in {"order status", "track order", "order tracking"}:
        return None
    if not status and not (timing and contains(
        text, r"arriv\w*|deliver\w*|come|reach|expect|aaye\w*|aye\w*|milega|lagenge"
    )):
        return None

    if contains(text, "mera|meri|mere|kab|kaha|kahan|nahi|nhi|batao|kitne"):
        timeline = ("Pin code ke hisaab se delivery mein 3–7 business days lagte hain. "
                    if timing else "")
        return ("Intezar ke liye maaf kijiye. " + timeline
                + "Apna order number share kijiye. Hamari support team "
                  "status check karne mein madad kar sakti hai.")
    timeline = ("Delivery takes 3–7 business days depending on your pin code. "
                if timing else "")
    apology = ("I'm sorry this has been frustrating. "
               if contains(text, "terrible|awful|worst|angry|frustrated|furious|"
                                 "ridiculous|unacceptable|horrible|annoyed|upset")
               else "I'm sorry for the uncertainty about your order. ")
    return (apology + timeline
            + "Please share your order number so our support team can help "
              "check its status.")
