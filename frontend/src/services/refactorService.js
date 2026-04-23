class RefactorService {
    async refactor(filePath, architecture = 'clean') {
        const response = await fetch('http://localhost:8000/api/refactor', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ file_path: filePath, architecture_type: architecture })
        });
        
        if (!response.ok) {
            throw new Error('Refactoring failed');
        }
        
        return response.json();
    }
    
    async downloadRefactoredCode(jobId) {
        window.open(`http://localhost:8000/api/refactor/${jobId}/download`, '_blank');
    }
    
    async getRefactoringStatus(jobId) {
        const response = await fetch(`http://localhost:8000/api/refactor/${jobId}/status`);
        return response.json();
    }
    
    async compareCode(original, refactored) {
        const response = await fetch('http://localhost:8000/api/compare', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ original, refactored })
        });
        
        return response.json();
    }
}

export default new RefactorService();