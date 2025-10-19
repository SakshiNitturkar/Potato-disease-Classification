
import React, { useState } from 'react';

function App() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);
  const handleSubmit = async (e) => {
    e.preventDefault();
    if(!file) return;
    const form = new FormData();
    form.append('file', file);
    const res = await fetch('http://localhost:8000/predict', {
      method: 'POST',
      body: form
    });
    const data = await res.json();
    setResult(data);
  };
  return (
    <div style={{padding:20, fontFamily:'Arial'}}>
      <h2>Potato Disease Classifier</h2>
      <form onSubmit={handleSubmit}>
        <input type="file" accept="image/*" onChange={e=>setFile(e.target.files[0])} />
        <button type="submit">Predict</button>
      </form>
      {result && <div style={{marginTop:20}}>
        <strong>Prediction:</strong> {result.prediction} <br/>
        <strong>Confidence:</strong> {result.confidence}
      </div>}
    </div>
  );
}

export default App;
