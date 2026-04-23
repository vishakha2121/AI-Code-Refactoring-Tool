import unittest
import asyncio
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../backend'))

from app.services.gemini_refactor import GeminiRefactor

class TestGeminiRefactor(unittest.TestCase):
    
    def setUp(self):
        self.refactor = GeminiRefactor()
    
    def test_refactor_simple_function(self):
        async def run_test():
            code = "def add(a,b): return a+b"
            result = await self.refactor.refactor(code, 'clean', None)
            self.assertIsNotNone(result)
            self.assertIsInstance(result, str)
            self.assertGreater(len(result), 0)
        
        asyncio.run(run_test())
    
    def test_refactor_with_type_hints(self):
        async def run_test():
            code = "def multiply(x,y): return x*y"
            result = await self.refactor.refactor(code, 'clean', None)
            self.assertIsNotNone(result)
        
        asyncio.run(run_test())
    
    def test_refactor_error_handling(self):
        async def run_test():
            code = "def divide(a,b): return a/b"
            result = await self.refactor.refactor(code, 'clean', None)
            self.assertIsNotNone(result)
        
        asyncio.run(run_test())
    
    def test_explain_refactoring(self):
        async def run_test():
            original = "def calc(x): return x*2"
            refactored = "def calculate_double(value: int) -> int:\n    return value * 2"
            result = await self.refactor.explain_refactoring(original, refactored)
            self.assertIsNotNone(result)
        
        asyncio.run(run_test())
    
    def test_refactor_empty_code(self):
        async def run_test():
            code = ""
            result = await self.refactor.refactor(code, 'clean', None)
            self.assertIsNotNone(result)
        
        asyncio.run(run_test())

if __name__ == '__main__':
    unittest.main()