import unittest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../backend'))

from app.services.ast_parser import ASTParser

class TestASTParser(unittest.TestCase):
    
    def setUp(self):
        self.parser = ASTParser()
    
    def test_parse_simple_function(self):
        code = """
def add(a, b):
    return a + b
"""
        result = self.parser.parse(code, 'python')
        self.assertIn('functions', result)
        self.assertEqual(len(result['functions']), 1)
        self.assertEqual(result['functions'][0]['name'], 'add')
    
    def test_parse_class(self):
        code = """
class Calculator:
    def add(self, a, b):
        return a + b
    
    def subtract(self, a, b):
        return a - b
"""
        result = self.parser.parse(code, 'python')
        self.assertIn('classes', result)
        self.assertEqual(len(result['classes']), 1)
        self.assertEqual(result['classes'][0]['name'], 'Calculator')
        self.assertEqual(len(result['classes'][0]['methods']), 2)
    
    def test_parse_imports(self):
        code = """
import os
import sys
from datetime import datetime
"""
        result = self.parser.parse(code, 'python')
        self.assertIn('imports', result)
        self.assertIn('os', result['imports'])
        self.assertIn('sys', result['imports'])
    
    def test_complexity_calculation(self):
        code = """
def complex_function(x):
    if x > 0:
        if x > 10:
            return "high"
        else:
            return "low"
    else:
        return "zero"
"""
        result = self.parser.parse(code, 'python')
        self.assertIn('complexity', result)
        self.assertGreater(result['complexity'], 1)
    
    def test_syntax_error_handling(self):
        code = "def invalid function("
        result = self.parser.parse(code, 'python')
        self.assertIn('error', result)
    
    def test_empty_code(self):
        code = ""
        result = self.parser.parse(code, 'python')
        self.assertIsNotNone(result)
    
    def test_unsupported_language(self):
        code = "print('hello')"
        result = self.parser.parse(code, 'ruby')
        self.assertIn('error', result)

if __name__ == '__main__':
    unittest.main()