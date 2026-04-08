import React, { useState, useEffect } from 'react'
import { searchAPI, getEngines } from './services/api'
import ResultCard from './components/ResultCard'

export default function App() {
  const [query, setQuery] = useState('')
  const [results, setResults] = useState([])
  const [engines, setEngines] = useState(['duckduckgo'])
  const [availableEngines, setAvailableEngines] = useState([])
  const [loading, setLoading] = useState(false)
  const [meta, setMeta] = useState(null)

  useEffect(() => {
    getEngines().then(d => setAvailableEngines(d.engines || [])).catch(() => {})
  }, [])

  const handleSearch = async (e) => {
    e?.preventDefault()
    if (!query.trim()) return
    setLoading(true)
    try {
      const data = await searchAPI(query, engines)
      setResults(data.results)
      setMeta({ cached: data.cached, took_ms: data.took_ms })
    } catch (err) {
      setResults([{ error: err.message }])
    } finally {
      setLoading(false)
    }
  }

  const toggleEngine = (e) => {
    setEngines(prev =>
      prev.includes(e) ? prev.filter(x => x !== e) : [...prev, e]
    )
  }

  return (
    <div style={{ maxWidth: 800, margin: '0 auto', padding: 20, fontFamily: 'system-ui, sans-serif' }}>
      <h1>🔍 Multi Search</h1>
      <form onSubmit={handleSearch} style={{ display: 'flex', gap: 8, marginBottom: 12 }}>
        <input
          value={query} onChange={e => setQuery(e.target.value)}
          placeholder="输入搜索关键词..."
          style={{ flex: 1, padding: '10px 14px', fontSize: 16, borderRadius: 8, border: '1px solid #ddd' }}
        />
        <button type="submit" disabled={loading} style={{ padding: '10px 24px', fontSize: 16, borderRadius: 8, cursor: 'pointer' }}>
          {loading ? '搜索中...' : '搜索'}
        </button>
      </form>

      <div style={{ display: 'flex', gap: 8, marginBottom: 16 }}>
        {availableEngines.map(e => (
          <label key={e} style={{ display: 'flex', alignItems: 'center', gap: 4, cursor: 'pointer' }}>
            <input type="checkbox" checked={engines.includes(e)} onChange={() => toggleEngine(e)} />
            {e}
          </label>
        ))}
      </div>

      {meta && (
        <div style={{ color: '#888', fontSize: 13, marginBottom: 12 }}>
          {meta.cached ? '📦 缓存结果' : '🌐 实时查询'} · 耗时 {meta.took_ms}ms
        </div>
      )}

      <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
        {results.map((r, i) => <ResultCard key={i} result={r} />)}
      </div>

      <style>{`
        .result-card { padding: 14px; border: 1px solid #e5e5e5; border-radius: 8px; }
        .result-card.error { color: #c00; background: #fef2f2; }
        .result-engine { display: inline-block; padding: 2px 8px; background: #f0f0f0; border-radius: 4px; font-size: 12px; margin-bottom: 6px; }
        .result-title { font-size: 17px; font-weight: 600; color: #1a0dab; text-decoration: none; display: block; }
        .result-title:hover { text-decoration: underline; }
        .result-url { font-size: 13px; color: #006621; margin: 2px 0; word-break: break-all; }
        .result-snippet { font-size: 14px; color: #444; margin-top: 4px; }
      `}</style>
    </div>
  )
}
