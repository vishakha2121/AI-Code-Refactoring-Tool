import React, { useState } from 'react';
import FileUploader from '../components/FileUploader';
import RefactoringResult from '../components/RefactoringResult';
import TestCases from '../components/TestCases';
import VulnerabilityReport from '../components/VulnerabilityReport';
import CICDConfig from '../components/CICDConfig';
import LoadingSpinner from '../components/LoadingSpinner';
import ErrorAlert from '../components/ErrorAlert';
import styles from '../styles/dashboard.module.css';

const Dashboard = () => {
    const [activeTab, setActiveTab] = useState('upload');
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);
    const [uploadedFile, setUploadedFile] = useState(null);
    const [refactoredData, setRefactoredData] = useState(null);
    const [testData, setTestData] = useState(null);
    const [vulnerabilities, setVulnerabilities] = useState([]);
    const [cicdConfig, setCicdConfig] = useState(null);

    const handleUploadComplete = async (data) => {
        setUploadedFile(data);
        setActiveTab('refactor');
        
        // Auto-start refactoring
        setLoading(true);
        try {
            const refactorResponse = await fetch('http://localhost:8000/api/refactor', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    file_path: data.file_path,
                    architecture_type: 'clean'
                })
            });
            const refactorResult = await refactorResponse.json();
            setRefactoredData(refactorResult);
            
            // Generate tests
            const testResponse = await fetch('http://localhost:8000/api/generate-tests', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    code: refactorResult.refactored_code,
                    framework: 'pytest'
                })
            });
            const testResult = await testResponse.json();
            setTestData(testResult);
            
            // Scan vulnerabilities
            const scanResponse = await fetch('http://localhost:8000/api/scan-vulnerabilities', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    code: refactorResult.refactored_code,
                    job_id: refactorResult.job_id
                })
            });
            const scanResult = await scanResponse.json();
            setVulnerabilities(scanResult.vulnerabilities || []);
            
        } catch (err) {
            setError(err.message);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className={styles.dashboard}>
            <header className={styles.header}>
                <h1>🤖 AI Code Refactoring Tool</h1>
                <p>Convert legacy code to modern architecture with AI</p>
            </header>

            <div className={styles.tabs}>
                <button onClick={() => setActiveTab('upload')} className={activeTab === 'upload' ? styles.active : ''}>
                    📤 Upload
                </button>
                <button onClick={() => setActiveTab('refactor')} disabled={!refactoredData} className={activeTab === 'refactor' ? styles.active : ''}>
                    🔄 Refactor
                </button>
                <button onClick={() => setActiveTab('tests')} disabled={!testData} className={activeTab === 'tests' ? styles.active : ''}>
                    🧪 Tests
                </button>
                <button onClick={() => setActiveTab('security')} disabled={vulnerabilities.length === 0} className={activeTab === 'security' ? styles.active : ''}>
                    🔒 Security
                </button>
                <button onClick={() => setActiveTab('cicd')} className={activeTab === 'cicd' ? styles.active : ''}>
                    🚀 CI/CD
                </button>
            </div>

            {error && <ErrorAlert message={error} onClose={() => setError(null)} />}
            {loading && <LoadingSpinner message="Processing code with AI..." />}

            <div className={styles.content}>
                {activeTab === 'upload' && (
                    <FileUploader onUploadComplete={handleUploadComplete} onUploadStart={() => setLoading(true)} />
                )}

                {activeTab === 'refactor' && refactoredData && (
                    <RefactoringResult 
                        originalCode={refactoredData.original_code}
                        refactoredCode={refactoredData.refactored_code}
                        architecture="clean"
                        onDownload={() => window.open(`http://localhost:8000/api/refactor/${refactoredData.job_id}/download`)}
                    />
                )}

                {activeTab === 'tests' && testData && (
                    <TestCases 
                        testCode={testData.test_code}
                        framework="pytest"
                        onDownload={() => window.open(`http://localhost:8000/api/tests/${refactoredData?.job_id}/download`)}
                    />
                )}

                {activeTab === 'security' && vulnerabilities.length > 0 && (
                    <VulnerabilityReport 
                        vulnerabilities={vulnerabilities}
                        onDownload={() => window.open(`http://localhost:8000/api/security/${refactoredData?.job_id}/report`)}
                    />
                )}

                {activeTab === 'cicd' && (
                    <CICDConfig 
                        config={cicdConfig}
                        platform="github_actions"
                        onGenerate={async (config) => {
                            const response = await fetch('http://localhost:8000/api/generate-cicd', {
                                method: 'POST',
                                headers: { 'Content-Type': 'application/json' },
                                body: JSON.stringify(config)
                            });
                            const result = await response.json();
                            setCicdConfig(result.config);
                        }}
                        onDownload={() => window.open('http://localhost:8000/api/cicd/download/github_actions.yml')}
                    />
                )}
            </div>
        </div>
    );
};

export default Dashboard;