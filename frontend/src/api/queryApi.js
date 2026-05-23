import axios from 'axios';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export async function askQuestion(question, filterType = 'All') {
  const payload = {
    question,
    n_results: 5
  };
  
  if (filterType && filterType !== 'All') {
    payload.filter_type = filterType;
  }
  
  const res = await axios.post(`${API_URL}/query`, payload);
  return res.data;
}

export async function getStatus() {
  const res = await axios.get(`${API_URL}/status`);
  return res.data;
}

export async function ingestRepo(repoUrl) {
  const formData = new FormData();
  formData.append('repo_url', repoUrl);
  const res = await axios.post(`${API_URL}/ingest`, formData, {
    headers: { 'Content-Type': 'multipart/form-data' }
  });
  return res.data;
}

export async function ingestZip(file) {
  const formData = new FormData();
  formData.append('file', file);
  const res = await axios.post(`${API_URL}/ingest`, formData, {
    headers: { 'Content-Type': 'multipart/form-data' }
  });
  return res.data;
}
