import React, { useState, useEffect } from 'react';
import styles from '../styles/components.module.css';

const DiffViewer = ({ oldCode, newCode }) => {
    const [diffLines, setDiffLines] = useState([]);

    useEffect(() => {
        computeDiff();
    }, [oldCode, newCode]);

    const computeDiff = () => {
        const oldLines = oldCode.split('\n');
        const newLines = newCode.split('\n');
        const maxLines = Math.max(oldLines.length, newLines.length);
        
        const diff = [];
        for (let i = 0; i < maxLines; i++) {
            const oldLine = oldLines[i] || '';
            const newLine = newLines[i] || '';
            
            let type = 'unchanged';
            if (oldLine !== newLine) {
                type = oldLine ? (newLine ? 'modified' : 'deleted') : 'added';
            }
            
            diff.push({
                lineNum: i + 1,
                old: oldLine,
                new: newLine,
                type
            });
        }
        
        setDiffLines(diff);
    };

    const getLineClass = (type) => {
        switch(type) {
            case 'added': return styles.addedLine;
            case 'deleted': return styles.deletedLine;
            case 'modified': return styles.modifiedLine;
            default: return styles.unchangedLine;
        }
    };

    return (
        <div className={styles.diffContainer}>
            <div className={styles.diffHeader}>
                <div className={styles.diffColumn}>Original</div>
                <div className={styles.diffColumn}>Refactored</div>
            </div>
            <div className={styles.diffContent}>
                {diffLines.map((line, idx) => (
                    <div key={idx} className={`${styles.diffRow} ${getLineClass(line.type)}`}>
                        <div className={styles.diffOld}>
                            <span className={styles.lineNum}>{line.lineNum}</span>
                            <span className={styles.lineContent}>{line.old}</span>
                        </div>
                        <div className={styles.diffNew}>
                            <span className={styles.lineNum}>{line.lineNum}</span>
                            <span className={styles.lineContent}>{line.new}</span>
                        </div>
                    </div>
                ))}
            </div>
        </div>
    );
};

export default DiffViewer;