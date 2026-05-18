import { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [file, setFile] = useState(null);
  const [analysis, setAnalysis] = useState("");
  const [loading, setLoading] = useState(false);

  const uploadResume = async () => {
    if (!file) {
      alert("Please select a resume PDF");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    setLoading(true);

    try {
      const response = await axios.post(
        "http://127.0.0.1:5000/analyze",
        formData
      );

      setAnalysis(response.data.analysis);
    } catch (error) {
      alert("Upload failed. Check backend is running.");
    }

    setLoading(false);
  };

  return (
    <div className="container">
      <h1>AI Resume Analyzer</h1>
      <p>Upload your resume PDF and get AI-powered ATS feedback.</p>

      <div className="card">
        <input
          type="file"
          accept=".pdf"
          onChange={(e) => setFile(e.target.files[0])}
        />

        <button onClick={uploadResume}>Analyze Resume</button>
      </div>

      {loading && <p className="loading">Analyzing...</p>}

      {analysis && (
        <div className="result">
          <h2>Analysis Result</h2>
          <div className="analysis-text">
           <pre>{analysis}</pre>
        </div>
        </div>
      )}
    </div>
  );
}

export default App;