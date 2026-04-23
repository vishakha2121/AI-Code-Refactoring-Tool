export const API_ENDPOINTS = {
    UPLOAD: '/api/upload',
    REFACTOR: '/api/refactor',
    GENERATE_TESTS: '/api/generate-tests',
    SCAN_VULNERABILITIES: '/api/scan-vulnerabilities',
    GENERATE_CICD: '/api/generate-cicd',
    DOWNLOAD_REFACTORED: '/api/refactor',
    DOWNLOAD_TESTS: '/api/tests',
    DOWNLOAD_REPORT: '/api/security',
    DOWNLOAD_CICD: '/api/cicd/download'
};

export const SUPPORTED_LANGUAGES = [
    { value: 'python', label: 'Python', extension: '.py' },
    { value: 'javascript', label: 'JavaScript', extension: '.js' },
    { value: 'java', label: 'Java', extension: '.java' }
];

export const ARCHITECTURE_TYPES = [
    { value: 'clean', label: 'Clean Architecture' },
    { value: 'mvc', label: 'MVC' },
    { value: 'layered', label: 'Layered Architecture' },
    { value: 'microservices', label: 'Microservices' }
];

export const TEST_FRAMEWORKS = [
    { value: 'pytest', label: 'pytest' },
    { value: 'unittest', label: 'unittest' },
    { value: 'jest', label: 'Jest' }
];

export const CI_PLATFORMS = [
    { value: 'github_actions', label: 'GitHub Actions' },
    { value: 'jenkins', label: 'Jenkins' }
];

export const SEVERITY_LEVELS = {
    CRITICAL: { color: '#dc2626', label: 'Critical' },
    HIGH: { color: '#ef4444', label: 'High' },
    MEDIUM: { color: '#f59e0b', label: 'Medium' },
    LOW: { color: '#10b981', label: 'Low' }
};