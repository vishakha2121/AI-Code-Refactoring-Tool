-- AI Code Refactoring Tool Database Schema

-- Drop tables if they exist (for clean setup)
DROP TABLE IF EXISTS code_embeddings;
DROP TABLE IF EXISTS cicd_configs;
DROP TABLE IF EXISTS vulnerabilities;
DROP TABLE IF EXISTS test_cases;
DROP TABLE IF EXISTS refactoring_jobs;
DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS code_files;

-- Table 1: Users
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    is_active INTEGER DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table 2: Code Files
CREATE TABLE IF NOT EXISTS code_files (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    filename TEXT NOT NULL,
    original_code TEXT NOT NULL,
    language TEXT DEFAULT 'python',
    file_size INTEGER DEFAULT 0,
    file_path TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- Table 3: Refactoring Jobs
CREATE TABLE IF NOT EXISTS refactoring_jobs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    code_file_id INTEGER,
    original_filename TEXT NOT NULL,
    original_code TEXT NOT NULL,
    refactored_code TEXT,
    architecture_type TEXT DEFAULT 'clean',
    status TEXT DEFAULT 'pending',
    error_message TEXT,
    processing_time REAL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (code_file_id) REFERENCES code_files(id)
);

-- Table 4: Test Cases
CREATE TABLE IF NOT EXISTS test_cases (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    job_id INTEGER,
    test_file_name TEXT NOT NULL,
    test_code TEXT NOT NULL,
    test_framework TEXT DEFAULT 'pytest',
    status TEXT DEFAULT 'generated',
    test_results TEXT,
    coverage_percent REAL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (job_id) REFERENCES refactoring_jobs(id)
);

-- Table 5: Vulnerabilities
CREATE TABLE IF NOT EXISTS vulnerabilities (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    job_id INTEGER,
    vulnerability_type TEXT NOT NULL,
    severity TEXT DEFAULT 'MEDIUM',
    line_number INTEGER,
    code_snippet TEXT,
    suggestion TEXT,
    cwe_id TEXT,
    detected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_fixed INTEGER DEFAULT 0,
    FOREIGN KEY (job_id) REFERENCES refactoring_jobs(id)
);

-- Table 6: Code Embeddings (for vector search)
CREATE TABLE IF NOT EXISTS code_embeddings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    code_snippet TEXT NOT NULL,
    embedding_vector TEXT NOT NULL,
    metadata TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table 7: CI/CD Configurations
CREATE TABLE IF NOT EXISTS cicd_configs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    job_id INTEGER,
    platform TEXT NOT NULL,
    yaml_content TEXT NOT NULL,
    filename TEXT,
    generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (job_id) REFERENCES refactoring_jobs(id)
);

-- Create indexes for better performance
CREATE INDEX idx_refactoring_jobs_user_id ON refactoring_jobs(user_id);
CREATE INDEX idx_refactoring_jobs_status ON refactoring_jobs(status);
CREATE INDEX idx_vulnerabilities_job_id ON vulnerabilities(job_id);
CREATE INDEX idx_test_cases_job_id ON test_cases(job_id);
CREATE INDEX idx_code_files_user_id ON code_files(user_id);

-- Insert sample data
INSERT OR IGNORE INTO users (id, username, email, password_hash) VALUES 
(1, 'demo_user', 'demo@example.com', 'demo_hash_123');

INSERT OR IGNORE INTO code_files (id, user_id, filename, original_code, language, file_size) VALUES 
(1, 1, 'sample_calculator.py', 'def add(a,b):\n    return a+b\n\ndef subtract(a,b):\n    return a-b', 'python', 68);

INSERT OR IGNORE INTO refactoring_jobs (id, user_id, original_filename, original_code, status, architecture_type) VALUES 
(1, 1, 'sample_calculator.py', 'def add(a,b):\n    return a+b', 'completed', 'clean');