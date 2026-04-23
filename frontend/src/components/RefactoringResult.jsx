import React, { useState } from 'react';
import CodeEditor from './CodeEditor';
import DiffViewer from './DiffViewer';
import styles from '../styles/components.module.css';

const RefactoringResult = ({ originalCode, refactoredCode, architecture, onDownload }) => {
    const [viewMode, setViewMode] = useState('side-by-side');

    return (
        <div className={styles.resultContainer}>
            <div className={styles.resultHeader}>
                <h3>Refactoring Results</h3>
                <div className={styles.viewToggle}>
                    <button 
                        className={`${styles.toggleBtn} ${viewMode === 'side-by-side' ? styles.active : ''}`}
                        onClick={() => setViewMode('side-by-side')}
                    >
                        Side by Side
                    </button>
                    <button 
                        className={`${styles.toggleBtn} ${viewMode === 'diff' ? styles.active : ''}`}
                        onClick={() => setViewMode('diff')}
                    >
                        Diff View
                    </button>
                    <button 
                        className={`${styles.toggleBtn} ${viewMode === 'separate' ? styles.active : ''}`}
                        onClick={() => setViewMode('separate')}
                    >
                        Separate
                    </button>
                </div>
            </div>

            <div className={styles.badgeContainer}>
                <span className={styles.architectureBadge}>Architecture: {architecture}</span>
            </div>

            {viewMode === 'side-by-side' && (
                <div className={styles.sideBySide}>
                    <CodeEditor code={originalCode} readOnly={true} title="Original (Legacy)" />
                    <CodeEditor code={refactoredCode} readOnly={true} title="Refactored (Modern)" />
                </div>
            )}

            {viewMode === 'diff' && (
                <DiffViewer oldCode={originalCode} newCode={refactoredCode} />
            )}

            {viewMode === 'separate' && (
                <div className={styles.separateView}>
                    <CodeEditor code={refactoredCode} readOnly={true} title="Refactored Code" />
                </div>
            )}

            <div className={styles.resultActions}>
                <button onClick={onDownload} className={styles.downloadBtn}>
                    💾 Download Refactored Code
                </button>
            </div>
        </div>
    );
};

export default RefactoringResult;