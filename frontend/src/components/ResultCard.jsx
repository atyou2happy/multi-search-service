import React from 'react'

export default function ResultCard({ result }) {
  if (result.error) {
    return <div className="result-card error"><strong>{result.engine}</strong>: {result.error}</div>
  }
  return (
    <div className="result-card">
      <div className="result-engine">{result.engine}</div>
      <a href={result.url} target="_blank" rel="noreferrer" className="result-title">
        {result.title}
      </a>
      <div className="result-url">{result.url}</div>
      <div className="result-snippet">{result.snippet}</div>
    </div>
  )
}
