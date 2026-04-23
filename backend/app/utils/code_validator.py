import ast
import subprocess
import tempfile

def validate_code_syntax(code: str, language: str = "python") -> dict:
    """Validate code syntax"""
    if language == "python":
        return _validate_python(code)
    elif language == "javascript":
        return _validate_javascript(code)
    else:
        return {"valid": False, "error": f"Unsupported language: {language}"}

def _validate_python(code: str) -> dict:
    """Validate Python syntax"""
    try:
        ast.parse(code)
        return {"valid": True, "error": None}
    except SyntaxError as e:
        return {"valid": False, "error": str(e), "line": e.lineno}

def _validate_javascript(code: str) -> dict:
    """Validate JavaScript syntax (basic)"""
    try:
        # Try to detect basic syntax errors
        import re
        # Check for unmatched brackets
        if code.count('{') != code.count('}'):
            return {"valid": False, "error": "Unmatched curly braces"}
        if code.count('(') != code.count(')'):
            return {"valid": False, "error": "Unmatched parentheses"}
        
        return {"valid": True, "error": None}
    except Exception as e:
        return {"valid": False, "error": str(e)}

def validate_imports(code: str) -> list:
    """Check for missing imports"""
    try:
        tree = ast.parse(code)
        imports = set()
        used_names = set()
        
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.add(alias.name.split('.')[0])
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imports.add(node.module.split('.')[0])
            elif isinstance(node, ast.Name):
                if isinstance(node.ctx, ast.Load):
                    used_names.add(node.id)
        
        missing = used_names - imports - set(dir(__builtins__))
        return list(missing)
    except:
        return []