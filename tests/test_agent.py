import unittest

from src.agent import MarketMaker
from src.main import run_simulation


class MarketMakerTests(unittest.TestCase):
    def test_quote_is_two_sided(self):
        agent = MarketMaker()
        quote = agent.make_quote(100)
        self.assertLess(quote.bid, quote.ask)

    def test_quote_widens_with_toxicity(self):
        agent = MarketMaker()
        normal = agent.make_quote(100, toxicity=0)
        toxic = agent.make_quote(100, toxicity=1)
        self.assertGreater(toxic.ask - toxic.bid, normal.ask - normal.bid)

    def test_inventory_limit_is_enforced(self):
        agent = MarketMaker(max_inventory=2)
        self.assertTrue(agent.execute_fill("buy", 100, 2))
        self.assertFalse(agent.execute_fill("buy", 100, 1))
        self.assertEqual(agent.inventory, 2)

    def test_cash_and_inventory_accounting(self):
        agent = MarketMaker()
        agent.execute_fill("buy", 99)
        agent.execute_fill("sell", 101)
        self.assertEqual(agent.inventory, 0)
        self.assertAlmostEqual(agent.cash, 2.0)

    def test_simulation_is_reproducible_and_bounded(self):
        first = run_simulation(steps=200, seed=11)
        second = run_simulation(steps=200, seed=11)
        self.assertEqual(first, second)
        self.assertLessEqual(abs(first["final_inventory"]), 10)


if __name__ == "__main__":
    unittest.main()
