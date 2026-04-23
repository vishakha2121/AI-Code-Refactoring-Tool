import React from 'react';
import styles from '../styles/components.module.css';

const LoadingSpinner = ({ message = 'Processing...' }) => {
    return (
        <div className={styles.spinnerOverlay}>
            <div className={styles.spinnerContainer}>
                <div className={styles.spinner}></div>
                <div className={styles.spinnerMessage}>{message}</div>
                <div className={styles.spinnerSubmessage}>This may take a few seconds</div>
            </div>
        </div>
    );
};

export default LoadingSpinner;