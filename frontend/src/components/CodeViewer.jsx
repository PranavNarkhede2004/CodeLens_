import React, { useEffect, useState } from 'react';
import { Light as SyntaxHighlighter } from 'react-syntax-highlighter';
import js from 'react-syntax-highlighter/dist/esm/languages/hljs/javascript';
import ts from 'react-syntax-highlighter/dist/esm/languages/hljs/typescript';
import { atomOneDark } from 'react-syntax-highlighter/dist/esm/styles/hljs';

SyntaxHighlighter.registerLanguage('javascript', js);
SyntaxHighlighter.registerLanguage('typescript', ts);

export default function CodeViewer({ citation }) {
  const [code, setCode] = useState('');

  useEffect(() => {
    if (!citation) return;
    
    // Simulate fetching the code. Since we don't have a file contents endpoint yet,
    // we'll render a placeholder that simulates the citation target.
    setCode(`// Code viewer for ${citation.file_path}
// Lines ${citation.start_line} to ${citation.end_line}

function getMernComponent() {
  // In a full production system, we'd fetch the exact file
  // contents and highlight the specific cited lines here.
  return {
    status: "success",
    message: "Citation verified!"
  };
}
`);
  }, [citation]);

  if (!citation) {
    return (
      <div className="code-viewer empty glass-panel">
        <div className="empty-state">
          <div className="empty-icon">{'</>'}</div>
          <p>Select a citation chip to view source code</p>
        </div>
      </div>
    );
  }

  const lineProps = (lineNumber) => {
    // Mock highlighting lines 7-10
    if (lineNumber >= 7 && lineNumber <= 10) {
      return { style: { backgroundColor: 'rgba(99, 102, 241, 0.2)', display: 'block', borderLeft: '3px solid #6366f1' } };
    }
    return {};
  };

  return (
    <div className="code-viewer glass-panel fade-in">
      <div className="code-header">
        <div className="window-controls">
          <span className="dot red"></span>
          <span className="dot yellow"></span>
          <span className="dot green"></span>
        </div>
        <div className="file-info">
          <span className="file-path">{citation.file_path}</span>
          <span className="lines-badge">L{citation.start_line}-{citation.end_line}</span>
        </div>
      </div>
      <div className="code-content">
        <SyntaxHighlighter 
          language={citation.file_path.endsWith('.ts') || citation.file_path.endsWith('.tsx') ? 'typescript' : 'javascript'}
          style={atomOneDark}
          showLineNumbers={true}
          wrapLines={true}
          lineProps={lineProps}
          customStyle={{ margin: 0, padding: '1.5rem', background: 'transparent', fontSize: '14px' }}
        >
          {code}
        </SyntaxHighlighter>
      </div>
    </div>
  );
}
