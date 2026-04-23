class UploadService {
    async uploadFile(file, onProgress) {
        const formData = new FormData();
        formData.append('file', file);
        
        return new Promise((resolve, reject) => {
            const xhr = new XMLHttpRequest();
            
            xhr.upload.addEventListener('progress', (e) => {
                if (e.lengthComputable && onProgress) {
                    const percent = (e.loaded / e.total) * 100;
                    onProgress(percent);
                }
            });
            
            xhr.addEventListener('load', () => {
                if (xhr.status === 200) {
                    resolve(JSON.parse(xhr.responseText));
                } else {
                    reject(new Error(`Upload failed: ${xhr.statusText}`));
                }
            });
            
            xhr.addEventListener('error', () => reject(new Error('Network error')));
            
            xhr.open('POST', 'http://localhost:8000/api/upload');
            xhr.send(formData);
        });
    }
    
    async getUploadedFiles() {
        const response = await fetch('http://localhost:8000/api/upload/list');
        return response.json();
    }
    
    validateFile(file) {
        const allowedTypes = ['.py', '.js', '.java', '.zip', '.txt'];
        const extension = '.' + file.name.split('.').pop();
        
        if (!allowedTypes.includes(extension)) {
            throw new Error(`File type ${extension} not supported. Allowed: ${allowedTypes.join(', ')}`);
        }
        
        if (file.size > 10 * 1024 * 1024) {
            throw new Error('File size must be less than 10MB');
        }
        
        return true;
    }
}

export default new UploadService();