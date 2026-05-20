import unittest
from src.bot import TradingBot

class TestTradingBot(unittest.TestCase):

    def setUp(self):
        self.bot = TradingBot()

    def test_initialization(self):
        self.assertIsNotNone(self.bot)

    def test_load_strategies(self):
        strategies = self.bot.load_strategies()
        self.assertGreater(len(strategies), 0)

    def test_execute_trade(self):
        result = self.bot.execute_trade('AAPL', 10)
        self.assertTrue(result)

    def test_get_balance(self):
        balance = self.bot.get_balance()
        self.assertIsInstance(balance, float)

if __name__ == '__main__':
    unittest.main()