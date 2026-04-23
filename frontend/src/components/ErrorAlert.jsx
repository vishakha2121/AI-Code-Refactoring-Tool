import React from 'react';
import styles from '../styles/components.module.css';

const ErrorAlert = ({ message, onClose, type = 'error' }) => {
    const icons = {
        error: '❌',
        warning: '⚠️',
        info: 'ℹ️',
        success: '✅'
    };

    return (
        <div className={`${styles.alertContainer} ${styles[type]}`}>
            <div className={styles.alertIcon}>{icons[type]}</div>
            <div className={styles.alertMessage}>{message}</div>
            {onClose && (
                <button onClick={onClose} className={styles.alertClose}>×</button>
            )}
        </div>
    );
};

export default ErrorAlert;