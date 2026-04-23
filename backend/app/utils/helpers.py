import re
from typing import Dict

def format_code(code: str, language: str = "python") -> str:
    """Format code nicely"""
    if language == "python":
        return _format_python(code)
    return code

def _format_python(code: str) -> str:
    """Basic Python formatting"""
    lines = code.split('\n')
    formatted = []
    indent_level = 0
    
    for line in lines:
        stripped = line.strip()
        
        # Decrease indent for closing brackets
        if stripped.startswith(('}', ']', ')')):
            indent_level = max(0, indent_level - 1)
        
        # Add indentation
        formatted_line = '    ' * indent_level + stripped
        
        # Increase indent for opening brackets
        if stripped.endswith((':', '{', '[', '(')):
            indent_level += 1
        
        formatted.append(formatted_line)
    
    return '\n'.join(formatted)

def detect_language(filename: str) -> str:
    """Detect programming language from filename"""
    ext_map = {
        '.py': 'python',
        '.js': 'javascript',
        '.jsx': 'javascript',
        '.ts': 'typescript',
        '.java': 'java',
        '.cpp': 'cpp',
        '.c': 'c',
        '.go': 'go',
        '.rs': 'rust'
    }
    
    ext = filename[filename.rfind('.'):] if '.' in filename else ''
    return ext_map.get(ext, 'unknown')

def generate_summary(code: str) -> Dict:
    """Generate code summary"""
    lines = code.split('\n')
    non_empty = [l for l in lines if l.strip()]
    
    return {
        "total_lines": len(lines),
        "code_lines": len(non_empty),
        "comment_lines": len([l for l in lines if l.strip().startswith('#')]),
        "blank_lines": len([l for l in lines if not l.strip()]),
        "functions": len(re.findall(r'def\s+\w+\s*\(', code)),
        "classes": len(re.findall(r'class\s+\w+', code)),
        "imports": len(re.findall(r'^(import|from)\s+', code, re.MULTILINE))
    }