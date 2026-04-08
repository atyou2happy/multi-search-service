import { useState, useEffect } from 'react'

const API = '/api/v1'

export default function App() {
  const [query, setQuery] = useState('')
  const [results, setResults] = useState(null)
  const [loading, setLoading] = useState(false)
  const [history, setHistory] = useState([])
  const [engines, setEngines] = useState({ duckduckgo: true, brave: false })

  useEffect(() => { loadHistory() }, [])

  const loadHistory = async () => {
    try {
      const r = await fetch(`${API}/history?limit=15`)
      const d = await r.json()
      setHistory(d.items || [])
    } catch {}
  }

  const search = async (q) => {
    const sq = q || query
    if (!sq.trim()) return
    setLoading(true)
    setResults(null)
    try {
      const activeEngines = Object.entries(engines).filter(([, v]) => v).map(([k]) => k).join(',')
      const url = `${API}/search?q=${encodeURIComponent(sq)}&max_results=20${activeEngines ? `&engines=${activeEngines}` : ''}`
      const r = await fetch(url)
      const d = await r.json()
      setResults(d)
      loadHistory()
    } catch (e) {
      setResults({ error: e.message })
    }
    setLoading(false)
  }

  const toggleEngine = (name) => {
    setEngines(prev => ({ ...prev, [name]: !prev[name] }))
  }

  return (
    <div className="container">
      <header>
        <h1>🔍 Multi Search</h1>
        <p>聚合搜索，一键多引擎</p>
      </header>

      <div className="engines">
        <label><input type="checkbox" checked={engines.duckduckgo} onChange={() => toggleEngine('duckduckgo')} /> DuckDuckGo</label>
        <label><input type="checkbox" checked={engines.brave} onChange={() => toggleEngine('brave')} /> Brave</label>
      </div>

      <div className="search-box">
        <input
          value={query}
          onChange={e => setQuery(e.target.value)}
          onKeyDown={e => e.key === 'Enter' && search()}
          placeholder="输入搜索关键词..."
          autoFocus
        />
        <button onClick={() => search()} disabled={loading || !query.trim()}>
          {loading ? '搜索中...' : '搜索'}
        </button>
      </div>

      {results && !results.error && (
        <div className="meta">
          找到 {results.total} 条结果{results.cached ? ' (缓存)' : ''} — 搜索词: {results.query}
        </div>
      )}

      {results?.error && <div className="meta" style={{color:'#f66'}}>错误: {results.error}</div>}

      {loading && <div className="loading">⏳ 正在搜索...</div>}

      <ul className="results">
        {results?.results?.map((r, i) => (
          <li key={i} className="result">
            <a href={r.url} target="_blank" rel="noopener">{r.title}</a>
            <div className="url">{r.url}</div>
            <div className="snippet">
              <span className="badge">{r.engine}</span>
              {r.snippet}
            </div>
          </li>
        ))}
      </ul>

      {history.length > 0 && (
        <div className="history">
          <h3>📜 搜索历史</h3>
          {history.map((h, i) => (
            <span key={i} className="history-item" onClick={() => { setQuery(h.query); search(h.query) }}>
              {h.query}
            </span>
          ))}
        </div>
      )}
    </div>
  )
}
