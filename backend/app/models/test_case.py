from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class TestCase(Base):
    __tablename__ = "test_cases"
    
    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("refactoring_jobs.id"), nullable=False)
    test_file_name = Column(String(255), nullable=False)
    test_code = Column(Text, nullable=False)
    test_framework = Column(String(50), default="pytest")
    status = Column(String(50), default="generated")
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            "id": self.id,
            "job_id": self.job_id,
            "test_file_name": self.test_file_name,
            "test_framework": self.test_framework,
            "status": self.status,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }