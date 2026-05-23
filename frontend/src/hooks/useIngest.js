import { useState } from 'react';
import { ingestRepo, ingestZip } from '../api/queryApi';

export function useIngest() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [result, setResult] = useState(null);

  const handleIngestCall = async (apiCall) => {
    setLoading(true);
    setError(null);
    setResult(null);
    try {
      const data = await apiCall();
      setResult(data);
    } catch (err) {
      console.error(err);
      setError(err.response?.data?.detail || err.message || 'An error occurred during ingestion.');
    } finally {
      setLoading(false);
    }
  };

  const executeIngest = (repoUrl) => handleIngestCall(() => ingestRepo(repoUrl));
  const executeZipIngest = (file) => handleIngestCall(() => ingestZip(file));

  return { loading, error, result, executeIngest, executeZipIngest };
}
