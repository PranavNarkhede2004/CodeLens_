import React, { useState } from 'react';
import { useIngest } from '../hooks/useIngest';

export default function IngestPanel() {
  const [mode, setMode] = useState('url'); // 'url' or 'zip'
  const [repoUrl, setRepoUrl] = useState('');
  const [file, setFile] = useState(null);
  
  const { loading, error, result, executeIngest, executeZipIngest } = useIngest();

  const handleSubmit = (e) => {
    e.preventDefault();
    if (mode === 'url' && repoUrl.trim()) {
      executeIngest(repoUrl);
    } else if (mode === 'zip' && file) {
      executeZipIngest(file);
    }
  };

  return (
    <div className="ingest-panel glass-panel fade-in">
      <div className="ingest-header">
        <div className="ingest-header-top">
          <h2><span className="icon">📦</span> Analyze New Repository</h2>
          <div className="ingest-tabs">
            <button 
              className={`tab-btn ${mode === 'url' ? 'active' : ''}`}
              onClick={() => setMode('url')}
              type="button"
            >GitHub URL</button>
            <button 
              className={`tab-btn ${mode === 'zip' ? 'active' : ''}`}
              onClick={() => setMode('zip')}
              type="button"
            >Upload .ZIP</button>
          </div>
        </div>
        <p>
          {mode === 'url' 
            ? "Provide a public GitHub URL to clone, chunk, and embed into the vector database." 
            : "Upload a local repository .zip file to bypass network downloads entirely."}
        </p>
      </div>
      
      <form onSubmit={handleSubmit} className="ingest-form">
        {mode === 'url' ? (
          <input 
            type="url" 
            placeholder="https://github.com/username/repo" 
            value={repoUrl}
            onChange={(e) => setRepoUrl(e.target.value)}
            disabled={loading}
            required
            className="ingest-input"
          />
        ) : (
          <input 
            type="file" 
            accept=".zip"
            onChange={(e) => setFile(e.target.files[0])}
            disabled={loading}
            required
            className="ingest-input file-input"
          />
        )}
        
        <button type="submit" disabled={loading || (mode === 'url' ? !repoUrl.trim() : !file)} className="ingest-button">
          {loading ? (
            <span className="loader loader-small"></span>
          ) : (
            mode === 'url' ? 'Clone Repository' : 'Upload & Extract'
          )}
        </button>
      </form>

      {loading && (
        <div className="ingest-status info">
          <span className="loader-icon">⏳</span>
          <p>Processing repository... This may take a few minutes depending on the size.</p>
        </div>
      )}

      {error && (
        <div className="ingest-status error">
          <span className="error-icon">⚠️</span>
          <p>{error}</p>
        </div>
      )}

      {result && (
        <div className="ingest-status success slide-up">
          <span className="success-icon">✅</span>
          <p>Successfully ingested! Extracted and embedded <strong>{result.total_chunks}</strong> AST chunks.</p>
        </div>
      )}
    </div>
  );
}
