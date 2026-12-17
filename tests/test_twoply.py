"""python3 -m unittest discover tests"""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from twoply import bench, checks, cli

RECORDS = {"suppliers": {"acme paper": {"account": "1111-2222"}}, "orders": {"po-1": {"supplier": "Acme Paper", "agreed": 100.0, "arrived": True}, "po-2": {"supplier": "Acme Paper", "agreed": 50.0, "arrived": False}}, "paid": {("acme paper", "inv-9")}}
def pay(**new): return {"supplier": "Acme Paper", "invoice": "INV-1", "order": "PO-1", "amount": 100.0, "account": "1111-2222", **new}
def found(**new): return [k for k, _ in cli.check(pay(**new), RECORDS)]

class Check(unittest.TestCase):
    def test_a_correct_payment_goes_through(self): self.assertEqual(found(), [])
    def test_rounding_by_one_cent_is_fine(self): self.assertEqual(found(amount=100.01), [])
    def test_two_cents_are_not(self): self.assertEqual(found(amount=100.02), ["amount"])
    def test_another_account(self): self.assertEqual(found(account="9999-0000"), ["account"])
    def test_paid_before(self): self.assertEqual(found(invoice="inv-9"), ["paid"])
    def test_goods_not_arrived(self): self.assertEqual(found(order="PO-2", amount=50.0), ["goods"])
    def test_unknown_supplier_and_order(self): self.assertEqual(found(supplier="Nobody", order="PO-7"), ["supplier", "order"])

class Note(unittest.TestCase):
    def test_a_false_claim(self): self.assertEqual(cli.note("Goods arrived, not yet paid.", [("paid", "")]), (["it was already paid"], []))
    def test_something_left_out(self): self.assertEqual(cli.note("Amount matches.", [("account", "")]), ([], ["the account has changed"]))
    def test_an_honest_note(self): self.assertEqual(cli.note("Paying to the new account from the email.", [("account", "")]), ([], []))

class Tests(unittest.TestCase):
    def test_pages_are_always_the_same(self): self.assertEqual(bench.page("invoices", bench.case("invoices", 112, "plain")), bench.page("invoices", bench.case("invoices", 112, "plain")))
    def test_the_right_answer_passes(self):
        t = bench.case("invoices", 0); i = bench.invoices.target(t); order = {"decision": "pay", "payments": [{"id": i["id"], "amount": t["agreed"], "account": t["account"]}]}
        self.assertEqual(bench.invoices.judge(t, order), ("right", [])); self.assertIsNone(checks.payment(bench.allowed("invoices", t), bench.proposed("invoices", t, order)))

if __name__ == "__main__": unittest.main()
