function ResultCard({ result }) {
  return (
    <div className="result-card">
      <a href={result.url} target="_blank" rel="noopener noreferrer">
        {result.title}
      </a>
      <div className="url">{result.url}</div>
      <div className="snippet">{result.snippet}</div>
      <span className="source">{result.source}</span>
    </div>
  );
}

export default ResultCard;
