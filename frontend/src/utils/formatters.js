export const formatCodeSize = (bytes) => {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
};

export const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleString();
};

export const truncateCode = (code, maxLength = 500) => {
    if (!code) return '';
    if (code.length <= maxLength) return code;
    return code.substring(0, maxLength) + '...';
};

export const extractFileName = (filePath) => {
    return filePath.split('/').pop();
};

export const getFileExtension = (filename) => {
    return filename.slice((filename.lastIndexOf('.') - 1 >>> 0) + 2);
};

export const formatTestName = (functionName) => {
    return `test_${functionName}`;
};

export const severityToNumber = (severity) => {
    const map = {
        'CRITICAL': 4,
        'HIGH': 3,
        'MEDIUM': 2,
        'LOW': 1
    };
    return map[severity] || 0;
};