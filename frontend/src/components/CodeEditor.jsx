import React, { useState, useEffect } from 'react';
import styles from '../styles/components.module.css';

const CodeEditor = ({ code, onChange, readOnly = false, language = 'python', title = 'Code Editor' }) => {
    const [lineCount, setLineCount] = useState(1);
    const [copied, setCopied] = useState(false);

    useEffect(() => {
        if (code) {
            setLineCount(code.split('\n').length);
        }
    }, [code]);

    const handleCopy = async () => {
        await navigator.clipboard.writeText(code);
        setCopied(true);
        setTimeout(() => setCopied(false), 2000);
    };

    const handleDownload = () => {
        const blob = new Blob([code], { type: 'text/plain' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `code_${Date.now()}.py`;
        a.click();
        URL.revokeObjectURL(url);
    };

    const lineNumbers = Array.from({ length: lineCount }, (_, i) => i + 1);

    return (
        <div className={styles.editorContainer}>
            <div className={styles.editorHeader}>
                <div className={styles.editorTitle}>{title}</div>
                <div className={styles.editorActions}>
                    <button onClick={handleCopy} className={styles.actionButton}>
                        {copied ? '✓ Copied!' : '📋 Copy'}
                    </button>
                    <button onClick={handleDownload} className={styles.actionButton}>
                        💾 Download
                    </button>
                </div>
            </div>
            <div className={styles.editorWrapper}>
                <div className={styles.lineNumbers}>
                    {lineNumbers.map(num => (
                        <div key={num} className={styles.lineNumber}>{num}</div>
                    ))}
                </div>
                <textarea
                    className={styles.codeArea}
                    value={code || ''}
                    onChange={(e) => onChange && onChange(e.target.value)}
                    readOnly={readOnly}
                    spellCheck={false}
                    style={{ fontFamily: 'monospace' }}
                />
            </div>
            <div className={styles.editorFooter}>
                <span>Language: {language}</span>
                <span>Lines: {lineCount}</span>
                <span>Chars: {code?.length || 0}</span>
            </div>
        </div>
    );
};

export default CodeEditor;