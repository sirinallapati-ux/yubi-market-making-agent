from dataclasses import dataclass


@dataclass(frozen=True)
class Quote:
    bid: float
    ask: float


class MarketMaker:
    """A small inventory-aware market maker for the supplied simulator."""

    def __init__(self, base_spread=0.20, max_inventory=10, inventory_skew=0.025):
        if base_spread <= 0:
            raise ValueError("base_spread must be positive")
        if max_inventory <= 0:
            raise ValueError("max_inventory must be positive")
        self.base_spread = float(base_spread)
        self.max_inventory = int(max_inventory)
        self.inventory_skew = float(inventory_skew)
        self.inventory = 0
        self.cash = 0.0
        self.fills = 0

    def make_quote(self, mid_price, volatility=0.0, toxicity=0.0):
        """Return a two-sided quote; widen it when volatility/toxicity rise."""
        if mid_price <= 0:
            raise ValueError("mid_price must be positive")
        risk_widening = max(0.0, volatility) * 0.5 + max(0.0, toxicity) * 0.15
        half_spread = self.base_spread / 2 + risk_widening
        reservation_price = mid_price - self.inventory * self.inventory_skew
        bid = reservation_price - half_spread
        ask = reservation_price + half_spread
        return Quote(bid=bid, ask=ask)

    def can_buy(self):
        return self.inventory < self.max_inventory

    def can_sell(self):
        return self.inventory > -self.max_inventory

    def execute_fill(self, side, price, quantity=1):
        """side='buy' means the agent buys; side='sell' means it sells."""
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        if side == "buy":
            if self.inventory + quantity > self.max_inventory:
                return False
            self.inventory += quantity
            self.cash -= price * quantity
        elif side == "sell":
            if self.inventory - quantity < -self.max_inventory:
                return False
            self.inventory -= quantity
            self.cash += price * quantity
        else:
            raise ValueError("side must be 'buy' or 'sell'")
        self.fills += 1
        return True

    def mark_to_market(self, mid_price):
        return self.cash + self.inventory * mid_price
