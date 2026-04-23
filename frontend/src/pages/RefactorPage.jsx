import React, { useState } from 'react';
import CodeEditor from '../components/CodeEditor';
import RefactoringResult from '../components/RefactoringResult';
import styles from '../styles/dashboard.module.css';

const RefactorPage = () => {
    const [originalCode, setOriginalCode] = useState('');
    const [refactoredCode, setRefactoredCode] = useState('');
    const [architecture, setArchitecture] = useState('clean');
    const [loading, setLoading] = useState(false);

    const handleRefactor = async () => {
        setLoading(true);
        try {
            const response = await fetch('http://localhost:8000/api/refactor', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    file_path: 'temp',
                    architecture_type: architecture
                })
            });
            const data = await response.json();
            setRefactoredCode(data.refactored_code);
        } catch (error) {
            console.error('Refactor error:', error);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className={styles.page}>
            <h2>Code Refactoring</h2>
            <div className={styles.architectureSelector}>
                <label>Target Architecture:</label>
                <select value={architecture} onChange={(e) => setArchitecture(e.target.value)}>
                    <option value="clean">Clean Architecture</option>
                    <option value="mvc">MVC</option>
                    <option value="layered">Layered</option>
                </select>
                <button onClick={handleRefactor} disabled={loading}>
                    {loading ? 'Refactoring...' : 'Start Refactoring'}
                </button>
            </div>
            <div className={styles.editorGrid}>
                <CodeEditor code={originalCode} onChange={setOriginalCode} title="Original Code" />
                <RefactoringResult 
                    originalCode={originalCode}
                    refactoredCode={refactoredCode}
                    architecture={architecture}
                />
            </div>
        </div>
    );
};

export default RefactorPage;