import React, { useState, useEffect } from 'react';
import styles from '../styles/dashboard.module.css';

const SettingsPage = () => {
    const [settings, setSettings] = useState({
        apiUrl: 'http://localhost:8000',
        theme: 'light',
        autoRefactor: true,
        generateTests: true,
        securityScan: true
    });

    useEffect(() => {
        const saved = localStorage.getItem('appSettings');
        if (saved) {
            setSettings(JSON.parse(saved));
        }
    }, []);

    const handleSave = () => {
        localStorage.setItem('appSettings', JSON.stringify(settings));
        alert('Settings saved successfully!');
    };

    return (
        <div className={styles.page}>
            <h2>Settings</h2>
            <div className={styles.settingsForm}>
                <div className={styles.settingGroup}>
                    <label>API URL</label>
                    <input 
                        type="text" 
                        value={settings.apiUrl}
                        onChange={(e) => setSettings({...settings, apiUrl: e.target.value})}
                    />
                </div>

                <div className={styles.settingGroup}>
                    <label>Theme</label>
                    <select 
                        value={settings.theme}
                        onChange={(e) => setSettings({...settings, theme: e.target.value})}
                    >
                        <option value="light">Light</option>
                        <option value="dark">Dark</option>
                    </select>
                </div>

                <div className={styles.settingGroup}>
                    <label>
                        <input 
                            type="checkbox" 
                            checked={settings.autoRefactor}
                            onChange={(e) => setSettings({...settings, autoRefactor: e.target.checked})}
                        />
                        Auto-refactor after upload
                    </label>
                </div>

                <div className={styles.settingGroup}>
                    <label>
                        <input 
                            type="checkbox" 
                            checked={settings.generateTests}
                            onChange={(e) => setSettings({...settings, generateTests: e.target.checked})}
                        />
                        Auto-generate tests
                    </label>
                </div>

                <div className={styles.settingGroup}>
                    <label>
                        <input 
                            type="checkbox" 
                            checked={settings.securityScan}
                            onChange={(e) => setSettings({...settings, securityScan: e.target.checked})}
                        />
                        Auto-scan for vulnerabilities
                    </label>
                </div>

                <button onClick={handleSave} className={styles.saveBtn}>
                    Save Settings
                </button>
            </div>
        </div>
    );
};

export default SettingsPage;