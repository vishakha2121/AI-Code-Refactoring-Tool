import React, { useState } from 'react';
import VulnerabilityReport from '../components/VulnerabilityReport';
import CodeEditor from '../components/CodeEditor';
import styles from '../styles/dashboard.module.css';

const SecurityPage = () => {
    const [code, setCode] = useState('');
    const [vulnerabilities, setVulnerabilities] = useState([]);
    const [scanning, setScanning] = useState(false);

    const handleScan = async () => {
        setScanning(true);
        try {
            const response = await fetch('http://localhost:8000/api/scan-vulnerabilities', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    code: code,
                    job_id: 1
                })
            });
            const data = await response.json();
            setVulnerabilities(data.vulnerabilities || []);
        } catch (error) {
            console.error('Scan error:', error);
        } finally {
            setScanning(false);
        }
    };

    return (
        <div className={styles.page}>
            <h2>Security Vulnerability Scanner</h2>
            <div className={styles.scanControls}>
                <button onClick={handleScan} disabled={scanning}>
                    {scanning ? 'Scanning...' : '🔍 Scan Code'}
                </button>
            </div>
            <div className={styles.editorGrid}>
                <CodeEditor code={code} onChange={setCode} title="Code to Scan" />
                <VulnerabilityReport vulnerabilities={vulnerabilities} />
            </div>
        </div>
    );
};

export default SecurityPage;