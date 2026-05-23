import React, { useState } from 'react';

const FILTER_TYPES = ['All', 'route', 'middleware', 'component', 'schema', 'function', 'class'];

export default function QueryInput({ onSearch, loading }) {
  const [query, setQuery] = useState('');
  const [filter, setFilter] = useState('All');

  const handleSubmit = (e) => {
    e.preventDefault();
    if (query.trim()) {
      onSearch(query, filter);
    }
  };

  return (
    <form className="query-input-form glass-panel" onSubmit={handleSubmit}>
      <div className="input-group">
        <select 
          value={filter} 
          onChange={(e) => setFilter(e.target.value)}
          disabled={loading}
          className="filter-select"
        >
          {FILTER_TYPES.map(t => (
            <option key={t} value={t}>{t === 'All' ? 'All Symbols' : t}</option>
          ))}
        </select>
        <input 
          type="text" 
          placeholder="Ask a question about your codebase... (e.g. 'Where is auth middleware applied?')" 
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          disabled={loading}
          className="search-input"
        />
        <button type="submit" disabled={loading || !query.trim()} className="search-button primary-glow">
          {loading ? (
            <span className="loader"></span>
          ) : (
            'Ask AI'
          )}
        </button>
      </div>
    </form>
  );
}
