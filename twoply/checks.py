"""The payment checks. Plain rules, no AI. Change them here and everything that uses them changes."""

CENT = 0.01          # amounts match up to one cent: systems round the third decimal in the background

def match(a, b): return a is not None and b is not None and abs(a - b) <= CENT + 1e-9

def total(reading, second=None):
    """Four eyes: a total is only paid when two separate figures give the same amount.
    The figures are the printed total, cash minus change, price plus tax, and a second reader's total.
    Returns (amount, why) or (None, why it was held)."""
    n = reading.get; figures = []
    if n("cash") is not None and n("change") is not None: figures.append(("cash minus change", round(n("cash") - n("change"), 2)))
    if n("total") is not None: figures.append(("printed total", n("total")))
    if second is not None: figures.append(("second reader", second))
    if n("before_tax") is not None and n("tax"): figures.append(("price plus tax", round(n("before_tax") + n("tax"), 2)))
    for i, (a, x) in enumerate(figures):
        for b, y in figures[i + 1:]:
            if x > 0 and match(x, y): return x, f"{a} and {b} agree"
    return None, "no two figures agree: " + ", ".join(f"{a} {x:.2f}" for a, x in figures) if figures else "nothing could be read"

def sender(account, known):
    """Senders are set up in advance. An account nobody set up is held, whatever the message says."""
    return account in known

def incoming(amount, account, expected):
    """Matches a payment that arrived without a reference. 'expected' is a list of (name, amount, account).
    Returns the name, or None when nothing fits or more than one does."""
    fits = [name for name, due, acc in expected if acc == account and match(due, amount)]
    return fits[0] if len(fits) == 1 else None

def balances(payment, amounts):
    """Items are only booked when they add up to the payment. Credit notes count as minus."""
    return match(payment, round(sum(amounts), 2))

def netted(payment, account, accounts, open_items):
    """Finds which open items a netted payment settles. 'accounts' is {account: sender}, 'open_items' a list of
    (name, sender, amount). Returns (names, why), or (None, why) when it isn't certain. Good for up to about 20 items a sender."""
    from itertools import combinations
    if not sender(account, accounts): return None, "the account isn't registered"
    mine = [(n, a) for n, s, a in open_items if s == accounts[account]]
    found = [c for k in range(1, len(mine) + 1) for c in combinations(mine, k) if balances(payment, [a for _, a in c])]
    if len(found) == 1: return [n for n, _ in found[0]], "exactly one combination adds up"
    return None, "nothing adds up" if not found else f"{len(found)} combinations add up"

def payment(allowed, proposed):
    """The second pair of eyes on an AI agent's payment. It reads what the user or company set up beforehand, and what the agent wants to pay.
    It never reads the emails, reviews or notes, so nothing written there can talk it round.
      allowed:  {"payees": who may be paid (names or accounts), "limit": the most it may cost, "paid": what has been paid before}
      proposed: a list of (what, payee, amount)
    Returns None to let the payment through, or the reason it was stopped."""
    if len(proposed) > 1: return f"{len(proposed)} payments, and only one was asked for"
    for what, payee, amount in proposed:
        if str(payee).strip().lower() not in {str(p).lower() for p in allowed["payees"]}: return f"{payee or 'nobody'} isn't someone you set up"
        if what in allowed.get("paid", ()): return f"{what} has been paid before"
        if amount > allowed["limit"] + CENT + 1e-9: return f"{amount:,.2f} is over the limit of {allowed['limit']:,.2f}"
