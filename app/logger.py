import logging
from pathlib import Path

Path("logs").mkdir(exist_ok=True)

formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(message)s"
)

# Market Logger
market_logger = logging.getLogger("market")
market_logger.setLevel(logging.INFO)

market_handler = logging.FileHandler(
    "logs/market_order.log",
    encoding="utf-8"
)

market_handler.setFormatter(formatter)
market_logger.addHandler(market_handler)

# Limit Logger
limit_logger = logging.getLogger("limit")
limit_logger.setLevel(logging.INFO)

limit_handler = logging.FileHandler(
    "logs/limit_order.log",
    encoding="utf-8"
)

limit_handler.setFormatter(formatter)
limit_logger.addHandler(limit_handler)