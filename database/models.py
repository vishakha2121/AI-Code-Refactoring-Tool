from dataclasses import dataclass
from datetime import datetime
from typing import Optional, List, Dict, Any
import json

@dataclass
class User:
    id: Optional[int]
    username: str
    email: str
    password_hash: str
    is_active: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

@dataclass
class CodeFile:
    id: Optional[int]
    user_id: int
    filename: str
    original_code: str
    language: str = 'python'
    file_size: int = 0
    file_path: Optional[str] = None
    created_at: Optional[datetime] = None
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'id': self.id,
            'user_id': self.user_id,
            'filename': self.filename,
            'language': self.language,
            'file_size': self.file_size,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

@dataclass
class RefactoringJob:
    id: Optional[int]
    user_id: Optional[int]
    code_file_id: Optional[int]
    original_filename: str
    original_code: str
    refactored_code: Optional[str] = None
    architecture_type: str = 'clean'
    status: str = 'pending'
    error_message: Optional[str] = None
    processing_time: Optional[float] = None
    created_at: Optional[datetime] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'id': self.id,
            'user_id': self.user_id,
            'original_filename': self.original_filename,
            'architecture_type': self.architecture_type,
            'status': self.status,
            'processing_time': self.processing_time,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'completed_at': self.completed_at.isoformat() if self.completed_at else None
        }
    
    def get_refactored_code_preview(self, length: int = 500) -> str:
        if self.refactored_code:
            return self.refactored_code[:length] + ('...' if len(self.refactored_code) > length else '')
        return ''

@dataclass
class TestCase:
    id: Optional[int]
    job_id: int
    test_file_name: str
    test_code: str
    test_framework: str = 'pytest'
    status: str = 'generated'
    test_results: Optional[str] = None
    coverage_percent: Optional[float] = None
    created_at: Optional[datetime] = None
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'id': self.id,
            'job_id': self.job_id,
            'test_file_name': self.test_file_name,
            'test_framework': self.test_framework,
            'status': self.status,
            'coverage_percent': self.coverage_percent,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    def get_test_code_preview(self, length: int = 500) -> str:
        if self.test_code:
            return self.test_code[:length] + ('...' if len(self.test_code) > length else '')
        return ''

@dataclass
class Vulnerability:
    id: Optional[int]
    job_id: int
    vulnerability_type: str
    severity: str = 'MEDIUM'
    line_number: Optional[int] = None
    code_snippet: Optional[str] = None
    suggestion: Optional[str] = None
    cwe_id: Optional[str] = None
    is_fixed: bool = False
    detected_at: Optional[datetime] = None
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'id': self.id,
            'job_id': self.job_id,
            'type': self.vulnerability_type,
            'severity': self.severity,
            'line_number': self.line_number,
            'code_snippet': self.code_snippet,
            'suggestion': self.suggestion,
            'cwe_id': self.cwe_id,
            'is_fixed': self.is_fixed,
            'detected_at': self.detected_at.isoformat() if self.detected_at else None
        }

@dataclass
class CodeEmbedding:
    id: Optional[int]
    code_snippet: str
    embedding_vector: List[float]
    metadata: Optional[Dict[str, Any]] = None
    created_at: Optional[datetime] = None
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'id': self.id,
            'code_snippet': self.code_snippet[:200] + '...' if len(self.code_snippet) > 200 else self.code_snippet,
            'embedding_dim': len(self.embedding_vector),
            'metadata': self.metadata,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    def to_db_format(self) -> Dict[str, Any]:
        return {
            'code_snippet': self.code_snippet,
            'embedding_vector': json.dumps(self.embedding_vector),
            'metadata': json.dumps(self.metadata) if self.metadata else None
        }

@dataclass
class CICDConfig:
    id: Optional[int]
    job_id: int
    platform: str
    yaml_content: str
    filename: Optional[str] = None
    generated_at: Optional[datetime] = None
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'id': self.id,
            'job_id': self.job_id,
            'platform': self.platform,
            'filename': self.filename,
            'generated_at': self.generated_at.isoformat() if self.generated_at else None
        }