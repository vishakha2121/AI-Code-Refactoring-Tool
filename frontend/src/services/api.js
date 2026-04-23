const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

class ApiService {
    async request(endpoint, options = {}) {
        const response = await fetch(`${API_BASE_URL}${endpoint}`, {
            ...options,
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            }
        });
        
        if (!response.ok) {
            throw new Error(`API Error: ${response.statusText}`);
        }
        
        return response.json();
    }
    
    async uploadFile(file) {
        const formData = new FormData();
        formData.append('file', file);
        
        const response = await fetch(`${API_BASE_URL}/upload`, {
            method: 'POST',
            body: formData
        });
        
        return response.json();
    }
    
    async refactorCode(filePath, architecture) {
        return this.request('/refactor', {
            method: 'POST',
            body: JSON.stringify({ file_path: filePath, architecture_type: architecture })
        });
    }
    
    async generateTests(code, framework) {
        return this.request('/generate-tests', {
            method: 'POST',
            body: JSON.stringify({ code, framework })
        });
    }
    
    async scanVulnerabilities(code, jobId) {
        return this.request('/scan-vulnerabilities', {
            method: 'POST',
            body: JSON.stringify({ code, job_id: jobId })
        });
    }
    
    async generateCICD(platform, language, testCommand) {
        return this.request('/generate-cicd', {
            method: 'POST',
            body: JSON.stringify({ platform, language, test_command: testCommand })
        });
    }
}

export default new ApiService();