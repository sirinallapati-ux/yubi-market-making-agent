import json
from .agent import MarketMaker
from .market import MarketSimulator


def run_simulation(steps=1000, seed=7):
    market = MarketSimulator(seed=seed)
    agent = MarketMaker()
    start_equity = agent.mark_to_market(market.mid_price)
    completed = 0

    for _ in range(steps):
        mid, toxicity, direction = market.step()
        quote = agent.make_quote(mid, volatility=0.10, toxicity=toxicity)
        side = market.incoming_order(
            quote, toxicity, direction, agent.can_buy(), agent.can_sell()
        )
        if side == "buy":
            completed += int(agent.execute_fill("buy", quote.bid))
        elif side == "sell":
            completed += int(agent.execute_fill("sell", quote.ask))

        # Core safety invariants checked on every simulation step.
        assert quote.bid < quote.ask
        assert -agent.max_inventory <= agent.inventory <= agent.max_inventory

    final_equity = agent.mark_to_market(market.mid_price)
    result = {
        "simulation_steps": steps,
        "fills": completed,
        "final_inventory": agent.inventory,
        "final_cash": round(agent.cash, 4),
        "final_mid_price": round(market.mid_price, 4),
        "starting_equity": round(start_equity, 4),
        "final_equity": round(final_equity, 4),
        "mark_to_market_pnl": round(final_equity - start_equity, 4),
    }
    return result


if __name__ == "__main__":
    print(json.dumps(run_simulation(), indent=2))
