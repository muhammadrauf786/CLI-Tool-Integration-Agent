import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

class TestToolAgent(unittest.TestCase):
    def test_imports(self):
        import tool_agent
        self.assertTrue(hasattr(tool_agent, 'get_weather'))
        self.assertTrue(hasattr(tool_agent, 'calculate_math'))
        self.assertEqual(tool_agent.calculate_math("2 * 5"), "10")

if __name__ == '__main__':
    unittest.main()
