
import random


class MarketSimulator:
    """Synthetic market with random and informed order flow."""

    def __init__(self, start_price=100.0, seed=7):
        if start_price <= 0:
            raise ValueError("Starting price must be positive.")

        self.mid_price = float(start_price)
        self.rng = random.Random(seed)

    def step(self):
        """
        Advance the synthetic market by one simulation step.

        Returns:
            tuple: (mid_price, toxicity, informed_direction)
        """
        price_change = self.rng.uniform(-0.15, 0.15)

        self.mid_price = max(1.0, self.mid_price + price_change)

        toxicity = self.rng.random()

        informed_direction = (
            1 if self.rng.random() >= 0.5 else -1
        )

        return self.mid_price, toxicity, informed_direction

    def incoming_order(
        self,
        quote,
        toxicity,
        informed_direction,
        can_buy,
        can_sell
    ):
        """
        Simulate incoming customer order flow.

        Returns:
            'buy'  - Customer buys from our ask.
            'sell' - Customer sells to our bid.
            None   - No executable order.
        """

        if not 0.0 <= toxicity <= 1.0:
            raise ValueError("Toxicity must be between 0 and 1.")

        if informed_direction not in (-1, 1):
            raise ValueError("Informed direction must be -1 or 1.")

        if not isinstance(can_buy, bool) or not isinstance(can_sell, bool):
            raise ValueError("can_buy and can_sell must be boolean values.")

        # Higher toxicity increases the probability of informed order flow.
        informed_probability = 0.15 + 0.65 * toxicity

        if self.rng.random() < informed_probability:

            # Informed buyers are more likely to lift our ask.
            if informed_direction > 0 and can_sell:
                return "sell"

            # Informed sellers are more likely to hit our bid.
            if informed_direction < 0 and can_buy:
                return "buy"

            return None

        # Otherwise, simulate ordinary customer order flow.
        side = "buy" if self.rng.random() < 0.5 else "sell"

        if side == "buy" and can_buy:
            return "buy"

        if side == "sell" and can_sell:
            return "sell"

        return None
