class CICDService {
    async generatePipeline(platform, language, testCommand) {
        const response = await fetch('http://localhost:8000/api/generate-cicd', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ platform, language, test_command: testCommand })
        });
        
        if (!response.ok) {
            throw new Error('Pipeline generation failed');
        }
        
        return response.json();
    }
    
    async downloadConfig(filename) {
        window.open(`http://localhost:8000/api/cicd/download/${filename}`, '_blank');
    }
    
    getPlatformTemplate(platform) {
        const templates = {
            'github_actions': '.github/workflows/ci.yml',
            'jenkins': 'Jenkinsfile',
            'gitlab_ci': '.gitlab-ci.yml'
        };
        return templates[platform] || templates['github_actions'];
    }
}

export default new CICDService();