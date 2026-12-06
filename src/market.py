import random


class MarketSimulator:
    """Synthetic market with random and informed order flow."""

    def __init__(self, start_price=100.0, seed=7):
        self.mid_price = float(start_price)
        self.rng = random.Random(seed)

    def step(self):
        # A bounded random price move keeps the demo reproducible.
        self.mid_price = max(1.0, self.mid_price + self.rng.uniform(-0.15, 0.15))
        toxicity = self.rng.random()
        informed_direction = 1 if self.rng.random() >= 0.5 else -1
        return self.mid_price, toxicity, informed_direction

    def incoming_order(self, quote, toxicity, informed_direction, can_buy, can_sell):
        """
        Return 'buy' if a customer sells to our bid, 'sell' if a customer
        buys from our ask, otherwise None. High-toxicity flow is more informed.
        """
        # Informed buyers are more likely to lift our ask; informed sellers hit bid.
        informed_probability = 0.15 + 0.65 * toxicity
        if self.rng.random() < informed_probability:
            if informed_direction > 0 and can_sell:
                return "sell"
            if informed_direction < 0 and can_buy:
                return "buy"
            return None

        side = "buy" if self.rng.random() < 0.5 else "sell"
        if side == "buy" and can_buy:
            return "buy"
        if side == "sell" and can_sell:
            return "sell"
        return None
