import React, { useState } from 'react';
import TestCases from '../components/TestCases';
import CodeEditor from '../components/CodeEditor';
import styles from '../styles/dashboard.module.css';

const TestPage = () => {
    const [sourceCode, setSourceCode] = useState('');
    const [testCode, setTestCode] = useState('');
    const [framework, setFramework] = useState('pytest');
    const [loading, setLoading] = useState(false);

    const handleGenerateTests = async () => {
        setLoading(true);
        try {
            const response = await fetch('http://localhost:8000/api/generate-tests', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    code: sourceCode,
                    framework: framework
                })
            });
            const data = await response.json();
            setTestCode(data.test_code);
        } catch (error) {
            console.error('Test generation error:', error);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className={styles.page}>
            <h2>Test Case Generator</h2>
            <div className={styles.testControls}>
                <select value={framework} onChange={(e) => setFramework(e.target.value)}>
                    <option value="pytest">pytest</option>
                    <option value="unittest">unittest</option>
                </select>
                <button onClick={handleGenerateTests} disabled={loading}>
                    {loading ? 'Generating...' : 'Generate Tests'}
                </button>
            </div>
            <div className={styles.editorGrid}>
                <CodeEditor code={sourceCode} onChange={setSourceCode} title="Source Code" />
                <TestCases testCode={testCode} framework={framework} />
            </div>
        </div>
    );
};

export default TestPage;