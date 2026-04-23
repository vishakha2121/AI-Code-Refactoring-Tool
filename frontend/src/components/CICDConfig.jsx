import React, { useState } from 'react';
import CodeEditor from './CodeEditor';
import styles from '../styles/components.module.css';

const CICDConfig = ({ config, platform, onDownload, onGenerate }) => {
    const [selectedPlatform, setSelectedPlatform] = useState(platform || 'github_actions');
    const [language, setLanguage] = useState('python');
    const [testCommand, setTestCommand] = useState('pytest');

    const handleGenerate = () => {
        onGenerate && onGenerate({
            platform: selectedPlatform,
            language: language,
            test_command: testCommand
        });
    };

    const platformLogos = {
        github_actions: '🐙',
        jenkins: '🔧',
        gitlab_ci: '🦊'
    };

    return (
        <div className={styles.cicdContainer}>
            <div className={styles.cicdHeader}>
                <h3>CI/CD Pipeline Configuration</h3>
            </div>

            <div className={styles.configForm}>
                <div className={styles.formGroup}>
                    <label>Platform</label>
                    <div className={styles.platformButtons}>
                        <button 
                            className={selectedPlatform === 'github_actions' ? styles.active : ''}
                            onClick={() => setSelectedPlatform('github_actions')}
                        >
                            🐙 GitHub Actions
                        </button>
                        <button 
                            className={selectedPlatform === 'jenkins' ? styles.active : ''}
                            onClick={() => setSelectedPlatform('jenkins')}
                        >
                            🔧 Jenkins
                        </button>
                    </div>
                </div>

                <div className={styles.formGroup}>
                    <label>Language</label>
                    <select value={language} onChange={(e) => setLanguage(e.target.value)}>
                        <option value="python">Python</option>
                        <option value="javascript">JavaScript</option>
                        <option value="java">Java</option>
                    </select>
                </div>

                <div className={styles.formGroup}>
                    <label>Test Command</label>
                    <input 
                        type="text" 
                        value={testCommand} 
                        onChange={(e) => setTestCommand(e.target.value)}
                        placeholder="pytest"
                    />
                </div>

                <button onClick={handleGenerate} className={styles.generateBtn}>
                    Generate Pipeline
                </button>
            </div>

            {config && (
                <div className={styles.configOutput}>
                    <div className={styles.configHeader}>
                        <span>{platformLogos[selectedPlatform]} {selectedPlatform}</span>
                        <button onClick={onDownload} className={styles.downloadBtn}>
                            Download Config
                        </button>
                    </div>
                    <CodeEditor code={config} readOnly={true} title="Pipeline Configuration" />
                </div>
            )}
        </div>
    );
};

export default CICDConfig;