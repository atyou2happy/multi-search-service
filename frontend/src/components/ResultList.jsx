import ResultCard from './ResultCard';

function ResultList({ results, loading }) {
  if (loading) {
    return (
      <div>
        {[1, 2, 3].map((i) => (
          <div key={i} className="loading-skeleton">
            <div style={{ height: 16, background: '#ddd', width: '60%', marginBottom: 8 }} />
            <div style={{ height: 12, background: '#ddd', width: '40%', marginBottom: 8 }} />
            <div style={{ height: 12, background: '#ddd', width: '80%' }} />
          </div>
        ))}
      </div>
    );
  }

  if (!results.length) return null;

  return (
    <div>
      {results.map((r, i) => (
        <ResultCard key={`${r.url}-${i}`} result={r} />
      ))}
    </div>
  );
}

export default ResultList;
