import React, { useState, useCallback } from 'react';
import styles from '../styles/components.module.css';

const FileUploader = ({ onUploadComplete, onUploadStart }) => {
    const [dragActive, setDragActive] = useState(false);
    const [uploading, setUploading] = useState(false);
    const [uploadProgress, setUploadProgress] = useState(0);

    const handleDrag = useCallback((e) => {
        e.preventDefault();
        e.stopPropagation();
        if (e.type === "dragenter" || e.type === "dragover") {
            setDragActive(true);
        } else if (e.type === "dragleave") {
            setDragActive(false);
        }
    }, []);

    const handleDrop = useCallback(async (e) => {
        e.preventDefault();
        e.stopPropagation();
        setDragActive(false);
        
        const files = e.dataTransfer.files;
        if (files && files[0]) {
            await handleUpload(files[0]);
        }
    }, []);

    const handleFileSelect = async (e) => {
        const files = e.target.files;
        if (files && files[0]) {
            await handleUpload(files[0]);
        }
    };

    const handleUpload = async (file) => {
        setUploading(true);
        onUploadStart && onUploadStart();
        
        const formData = new FormData();
        formData.append('file', file);
        
        try {
            const response = await fetch('http://localhost:8000/api/upload', {
                method: 'POST',
                body: formData
            });
            
            const data = await response.json();
            setUploadProgress(100);
            
            setTimeout(() => {
                onUploadComplete && onUploadComplete(data);
                setUploading(false);
            }, 500);
        } catch (error) {
            console.error('Upload error:', error);
            setUploading(false);
            alert('Upload failed: ' + error.message);
        }
    };

    return (
        <div className={styles.uploaderContainer}>
            <div
                className={`${styles.dropZone} ${dragActive ? styles.dragActive : ''}`}
                onDragEnter={handleDrag}
                onDragLeave={handleDrag}
                onDragOver={handleDrag}
                onDrop={handleDrop}
            >
                <input
                    type="file"
                    id="fileInput"
                    className={styles.fileInput}
                    onChange={handleFileSelect}
                    accept=".py,.js,.java,.zip,.txt"
                />
                <label htmlFor="fileInput" className={styles.uploadLabel}>
                    <div className={styles.uploadIcon}>📁</div>
                    <div className={styles.uploadTitle}>Drag & Drop or Click to Upload</div>
                    <div className={styles.uploadSubtitle}>Supports .py, .js, .java, .zip files</div>
                </label>
            </div>
            
            {uploading && (
                <div className={styles.progressContainer}>
                    <div className={styles.progressBar}>
                        <div 
                            className={styles.progressFill} 
                            style={{ width: `${uploadProgress}%` }}
                        ></div>
                    </div>
                    <div className={styles.progressText}>Uploading... {uploadProgress}%</div>
                </div>
            )}
        </div>
    );
};

export default FileUploader;