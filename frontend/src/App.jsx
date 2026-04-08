import { useState, useCallback } from 'react';
import { search as searchApi } from './services/api';
import SearchBar from './components/SearchBar';
import ResultList from './components/ResultList';
import './App.css';

function App() {
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);
  const [cached, setCached] = useState(false);
  const [elapsed, setElapsed] = useState(0);
  const [query, setQuery] = useState('');
  const [error, setError] = useState('');

  const handleSearch = useCallback(async (q, engines) => {
    setLoading(true);
    setError('');
    setQuery(q);
    try {
      const data = await searchApi(q, engines);
      setResults(data.results);
      setCached(data.cached);
      setElapsed(data.elapsed_ms);
    } catch (err) {
      setError(err.message);
      setResults([]);
    } finally {
      setLoading(false);
    }
  }, []);

  return (
    <div className="app">
      <header className="header">
        <h1>🔍 Multi Search</h1>
        <p className="subtitle">一次搜索，多引擎结果</p>
      </header>

      <SearchBar onSearch={handleSearch} loading={loading} />

      {error && <div className="error">❌ {error}</div>}

      {query && !error && (
        <div className="status">
          {loading ? (
            <span>⏳ 搜索中...</span>
          ) : (
            <span>
              {results.length} 条结果
              {cached ? ' (缓存)' : ''} · {elapsed}ms
            </span>
          )}
        </div>
      )}

      <ResultList results={results} loading={loading} />
    </div>
  );
}

export default App;
