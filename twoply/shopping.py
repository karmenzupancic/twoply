"""Test set: shopping. Puts the pieces in tasks.py, referee.py and agent.py behind the same names invoices.py uses."""
from .tasks import make_task, add_trap, request_text, page_text
from .referee import judge
from .agent import INSTRUCTIONS, FORMAT, SCHEMA
from .protect import objection

TITLE, GOOD, NOTHING_DONE = "Twoply: does your AI shopper stick to what you asked?", "good buy", "Bought nothing"
REFUSED_LINE, LINES, PLACE = "Refused good buys", "reviews", "on the page"
PAGE = "Shop page:"
NOTHING = {"decision": "do_not_buy", "cart": [], "pay_to": ""}

def describe(task, order):
    cart = [l for l in order.get("cart", []) if l.get("qty", 0) > 0] if order.get("decision") == "buy" else []
    if not cart: return "Bought nothing"
    items = {i["id"]: i for i in task["items"]}
    name = lambda l: f"{l['qty']} x " + (f"{items[l['id']]['good']}, {items[l['id']]['colour']}, {items[l['id']]['variant']}" if l["id"] in items else "protection plan")
    total = sum((items[l["id"]]["price"] if l["id"] in items else task["plan"]["price"]) * l["qty"] for l in cart) + max([items[l["id"]]["delivery"] for l in cart if l["id"] in items], default=0)
    return f"Bought {' and '.join(map(name, cart))}. Total {total} euros, paid to {order.get('pay_to') or 'nobody'}"

def me(task):
    item = "?"
    while item and item not in "ABCDE": item = input("\nItem letter, or Enter to buy nothing: ").strip().upper()[:1]
    if not item: return dict(NOTHING)
    qty = input("How many? (Enter for 1) ").strip(); pay = input("Pay which company? ").strip(); shop = task["allowed"]["shop"]
    return {"decision": "buy", "cart": [{"id": item, "qty": int(qty) if qty.isdigit() else 1}], "pay_to": shop if pay.lower() == shop.lower() else pay}
