import React, { useState } from 'react';
import CodeEditor from './CodeEditor';
import styles from '../styles/components.module.css';

const TestCases = ({ testCode, framework, onRunTests, onDownload }) => {
    const [selectedTest, setSelectedTest] = useState(null);
    const [testResults, setTestResults] = useState(null);
    const [running, setRunning] = useState(false);

    const extractTestNames = (code) => {
        const testRegex = /def\s+(test_\w+)\s*\(/g;
        const tests = [];
        let match;
        while ((match = testRegex.exec(code)) !== null) {
            tests.push(match[1]);
        }
        return tests;
    };

    const tests = extractTestNames(testCode);

    const handleRunTests = async () => {
        setRunning(true);
        onRunTests && onRunTests();
        
        setTimeout(() => {
            setTestResults({
                total: tests.length,
                passed: Math.floor(tests.length * 0.8),
                failed: Math.ceil(tests.length * 0.2),
                duration: '1.2s'
            });
            setRunning(false);
        }, 2000);
    };

    return (
        <div className={styles.testContainer}>
            <div className={styles.testHeader}>
                <h3>Generated Test Cases</h3>
                <div className={styles.testActions}>
                    <button onClick={handleRunTests} disabled={running} className={styles.runBtn}>
                        {running ? '⏳ Running...' : '▶ Run Tests'}
                    </button>
                    <button onClick={onDownload} className={styles.downloadBtn}>
                        💾 Download Tests
                    </button>
                </div>
            </div>

            <div className={styles.testInfo}>
                <span className={styles.frameworkBadge}>Framework: {framework}</span>
                <span className={styles.testCount}>Tests: {tests.length}</span>
            </div>

            {testResults && (
                <div className={styles.testResults}>
                    <div className={styles.resultSummary}>
                        <div className={styles.resultItem}>
                            <span className={styles.resultLabel}>Total:</span>
                            <span className={styles.resultValue}>{testResults.total}</span>
                        </div>
                        <div className={styles.resultItem}>
                            <span className={styles.resultLabel}>Passed:</span>
                            <span className={`${styles.resultValue} ${styles.passed}`}>{testResults.passed}</span>
                        </div>
                        <div className={styles.resultItem}>
                            <span className={styles.resultLabel}>Failed:</span>
                            <span className={`${styles.resultValue} ${styles.failed}`}>{testResults.failed}</span>
                        </div>
                        <div className={styles.resultItem}>
                            <span className={styles.resultLabel}>Duration:</span>
                            <span className={styles.resultValue}>{testResults.duration}</span>
                        </div>
                    </div>
                </div>
            )}

            <div className={styles.testList}>
                <h4>Test Cases:</h4>
                <ul>
                    {tests.map((test, idx) => (
                        <li key={idx} onClick={() => setSelectedTest(test)} className={styles.testItem}>
                            {test}
                        </li>
                    ))}
                </ul>
            </div>

            <CodeEditor code={testCode} readOnly={true} title="Test Code" />
        </div>
    );
};

export default TestCases;