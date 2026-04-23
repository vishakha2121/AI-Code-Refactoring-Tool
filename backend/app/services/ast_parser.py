import ast
import inspect
from typing import Dict, List, Any

class ASTParser:
    """Parse code into Abstract Syntax Tree"""
    
    def parse(self, code: str, language: str = "python") -> Dict[str, Any]:
        """Parse code and return AST structure"""
        if language == "python":
            return self._parse_python(code)
        else:
            return {"error": f"Language {language} not supported yet"}
    
    def _parse_python(self, code: str) -> Dict[str, Any]:
        """Parse Python code"""
        try:
            tree = ast.parse(code)
            
            # Extract information
            functions = []
            classes = []
            imports = []
            
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    functions.append({
                        "name": node.name,
                        "lineno": node.lineno,
                        "args": [arg.arg for arg in node.args.args],
                        "decorators": [self._get_decorator_name(d) for d in node.decorator_list]
                    })
                elif isinstance(node, ast.ClassDef):
                    classes.append({
                        "name": node.name,
                        "lineno": node.lineno,
                        "methods": [m.name for m in node.body if isinstance(m, ast.FunctionDef)]
                    })
                elif isinstance(node, ast.Import):
                    for alias in node.names:
                        imports.append(alias.name)
                elif isinstance(node, ast.ImportFrom):
                    imports.append(f"{node.module}.{node.names[0].name}" if node.names else node.module)
            
            return {
                "type": "module",
                "functions": functions,
                "classes": classes,
                "imports": imports,
                "total_lines": len(code.split('\n')),
                "complexity": self._estimate_complexity(tree)
            }
        
        except SyntaxError as e:
            return {"error": f"Syntax error: {str(e)}"}
    
    def _get_decorator_name(self, decorator):
        """Extract decorator name"""
        if isinstance(decorator, ast.Name):
            return decorator.id
        elif isinstance(decorator, ast.Attribute):
            return f"{decorator.value.id}.{decorator.attr}" if hasattr(decorator.value, 'id') else str(decorator.attr)
        return "unknown"
    
    def _estimate_complexity(self, tree) -> int:
        """Estimate cyclomatic complexity"""
        complexity = 1  # Base complexity
        for node in ast.walk(tree):
            if isinstance(node, (ast.If, ast.While, ast.For, ast.And, ast.Or)):
                complexity += 1
            elif isinstance(node, ast.BoolOp):
                complexity += len(node.values) - 1
        return complexity