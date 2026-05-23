import React from 'react';
import ReactMarkdown from 'react-markdown';

export default function AnswerPanel({ answer, citations, onCitationClick }) {
  if (!answer) return null;

  return (
    <div className="answer-panel glass-panel slide-up">
      <div className="answer-content">
        <h3>AI Assistant Answer</h3>
        <div className="markdown-body">
          <ReactMarkdown>{answer}</ReactMarkdown>
        </div>
      </div>
      
      {citations && citations.length > 0 && (
        <div className="citations-list">
          <h4><span className="icon">📄</span> Referenced Files</h4>
          <div className="chips-container">
            {citations.map((cite, index) => (
              <button 
                key={index} 
                className="citation-chip"
                onClick={() => onCitationClick(cite)}
              >
                <span className="chip-file">{cite.file_path.split('/').pop()}</span>
                <span className="chip-lines">:{cite.start_line}-{cite.end_line}</span>
              </button>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
