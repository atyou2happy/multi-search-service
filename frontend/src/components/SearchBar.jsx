import { useState } from 'react';

const ENGINE_OPTIONS = [
  { id: 'duckduckgo', label: 'DuckDuckGo', defaultChecked: true },
  { id: 'brave', label: 'Brave', defaultChecked: false },
];

function SearchBar({ onSearch, loading }) {
  const [query, setQuery] = useState('');
  const [engines, setEngines] = useState(['duckduckgo']);

  const handleSubmit = (e) => {
    e.preventDefault();
    if (query.trim()) onSearch(query.trim(), engines);
  };

  const toggleEngine = (id) => {
    setEngines((prev) =>
      prev.includes(id) ? prev.filter((e) => e !== id) : [...prev, id]
    );
  };

  return (
    <form onSubmit={handleSubmit}>
      <div className="search-bar">
        <input
          type="text"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="搜索..."
          autoFocus
          disabled={loading}
        />
        <button type="submit" disabled={loading || !query.trim()}>
          {loading ? '⏳' : '🔍'} 搜索
        </button>
      </div>
      <div className="engine-select">
        {ENGINE_OPTIONS.map((eng) => (
          <label key={eng.id}>
            <input
              type="checkbox"
              checked={engines.includes(eng.id)}
              onChange={() => toggleEngine(eng.id)}
              disabled={loading}
            />
            {eng.label}
          </label>
        ))}
      </div>
    </form>
  );
}

export default SearchBar;
