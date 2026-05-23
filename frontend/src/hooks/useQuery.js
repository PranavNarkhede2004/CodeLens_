import { useState } from 'react';
import { askQuestion } from '../api/queryApi';

export function useQuery() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [result, setResult] = useState(null);

  const executeQuery = async (question, filterType) => {
    setLoading(true);
    setError(null);
    
    try {
      const data = await askQuestion(question, filterType);
      setResult(data);
    } catch (err) {
      console.error(err);
      setError(err.response?.data?.detail || err.message || 'An error occurred');
    } finally {
      setLoading(false);
    }
  };

  return { loading, error, result, executeQuery };
}
