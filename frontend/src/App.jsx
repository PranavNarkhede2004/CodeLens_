import React, { useState } from 'react';
import QueryInput from './components/QueryInput';
import AnswerPanel from './components/AnswerPanel';
import CodeViewer from './components/CodeViewer';
import IngestPanel from './components/IngestPanel';
import { useQuery } from './hooks/useQuery';
import './index.css';

function App() {
  const { loading, error, result, executeQuery } = useQuery();
  const [activeCitation, setActiveCitation] = useState(null);

  const handleSearch = (query, filterType) => {
    setActiveCitation(null);
    executeQuery(query, filterType);
  };

  return (
    <div className="app-container">
      <div className="background-shapes">
        <div className="shape shape-1"></div>
        <div className="shape shape-2"></div>
        <div className="shape shape-3"></div>
      </div>
      
      <header className="app-header glass-panel">
        <div className="logo-container">
          <div className="logo-icon">M</div>
          <h1>MERN Codebase Q&A</h1>
        </div>
        <p className="subtitle">AI-powered architectural exploration with AST chunking</p>
      </header>

      <main className="main-content">
        <section className="ingest-section">
          <IngestPanel />
        </section>

        <section className="search-section">
          <QueryInput onSearch={handleSearch} loading={loading} />
          {error && (
            <div className="error-banner glass-panel">
              <span className="error-icon">⚠️</span>
              {error}
            </div>
          )}
        </section>

        <section className="results-layout">
          <div className="left-panel">
            <AnswerPanel 
              answer={result?.answer} 
              citations={result?.citations}
              onCitationClick={setActiveCitation}
            />
          </div>
          <div className="right-panel">
            <CodeViewer citation={activeCitation} />
          </div>
        </section>
      </main>
    </div>
  );
}

export default App;
