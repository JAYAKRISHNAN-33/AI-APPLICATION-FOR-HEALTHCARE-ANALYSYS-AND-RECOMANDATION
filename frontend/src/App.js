import React, { useState } from 'react';
import './App.css';

const SYMPTOMS = [
  'Fever', 'Cough', 'Fatigue', 'Difficulty Breathing', 'Headache',
  'Body Pain', 'Sore Throat', 'Runny Nose', 'Nausea', 'Vomiting',
  'Diarrhea', 'Chest Pain', 'Loss of Taste', 'Loss of Smell', 'Rash'
];

function App() {
  const [selectedSymptoms, setSelectedSymptoms] = useState([]);
  const [age, setAge] = useState(30);
  const [gender, setGender] = useState('Male');
  const [hasChronic, setHasChronic] = useState(false);
  const [hasAllergies, setHasAllergies] = useState(false);
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleSymptomToggle = (symptom) => {
    setSelectedSymptoms(prev =>
      prev.includes(symptom)
        ? prev.filter(s => s !== symptom)
        : [...prev, symptom]
    );
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (selectedSymptoms.length === 0) {
      alert('Please select at least one symptom');
      return;
    }

    setLoading(true);

    try {
      const response = await fetch('http://localhost:8000/predict', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          symptoms: selectedSymptoms.map(s => s.toLowerCase().replace(' ', '_')),
          age: parseInt(age),
          gender: gender,
          has_chronic_disease: hasChronic,
          has_allergies: hasAllergies
        })
      });

      const data = await response.json();
      setResults(data);
    } catch (error) {
      console.error('Error:', error);
      alert('Failed to get prediction. Make sure the backend is running.');
    } finally {
      setLoading(false);
    }
  };

  const getRiskClass = (level) => {
    if (level.includes('Low')) return 'risk-low';
    if (level.includes('Moderate')) return 'risk-moderate';
    return 'risk-high';
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>🏥 AI Rural Healthcare Assistant</h1>
        <p>Deep Learning Based Disease Prediction System</p>
      </header>

      <div className="container">
        <div className="input-section">
          <h2>Patient Information</h2>
          
          <div className="form-group">
            <label>Age:</label>
            <input
              type="number"
              value={age}
              onChange={(e) => setAge(e.target.value)}
              min="1"
              max="120"
            />
          </div>

          <div className="form-group">
            <label>Gender:</label>
            <select value={gender} onChange={(e) => setGender(e.target.value)}>
              <option>Male</option>
              <option>Female</option>
              <option>Other</option>
            </select>
          </div>

          <div className="form-group checkbox">
            <label>
              <input
                type="checkbox"
                checked={hasChronic}
                onChange={(e) => setHasChronic(e.target.checked)}
              />
              Has Chronic Disease
            </label>
          </div>

          <div className="form-group checkbox">
            <label>
              <input
                type="checkbox"
                checked={hasAllergies}
                onChange={(e) => setHasAllergies(e.target.checked)}
              />
              Has Known Allergies
            </label>
          </div>

          <h2>Select Symptoms</h2>
          <div className="symptoms-grid">
            {SYMPTOMS.map(symptom => (
              <div key={symptom} className="symptom-item">
                <label>
                  <input
                    type="checkbox"
                    checked={selectedSymptoms.includes(symptom)}
                    onChange={() => handleSymptomToggle(symptom)}
                  />
                  {symptom}
                </label>
              </div>
            ))}
          </div>

          <button
            className="analyze-btn"
            onClick={handleSubmit}
            disabled={loading}
          >
            {loading ? 'Analyzing...' : '🔍 Analyze Symptoms'}
          </button>
        </div>

        {results && (
          <div className="results-section">
            <h2>📊 Analysis Results</h2>

            <div className="diseases-section">
              <h3>Possible Diseases</h3>
              {results.diseases.map((disease, idx) => (
                <div key={idx} className="disease-item">
                  <span className="disease-name">{disease.disease}</span>
                  <span className="disease-prob">{disease.probability.toFixed(1)}%</span>
                  <div className="progress-bar">
                    <div
                      className="progress-fill"
                      style={{ width: `${disease.probability}%` }}
                    ></div>
                  </div>
                </div>
              ))}
            </div>

            <div className={`risk-section ${getRiskClass(results.risk_assessment.level)}`}>
              <h3>Risk Assessment</h3>
              <p><strong>Level:</strong> {results.risk_assessment.level}</p>
              <p><strong>Confidence:</strong> {results.risk_assessment.confidence.toFixed(1)}%</p>
            </div>

            <div className="recommendation-section">
              <h3>Recommendations</h3>
              <p><strong>Action:</strong> {results.recommendation.action}</p>
              <p><strong>Advice:</strong> {results.recommendation.advice}</p>
              <p><strong>Urgency:</strong> {results.recommendation.urgency}</p>
            </div>

            <div className="disclaimer">
              ⚠️ This is an AI prediction. Please consult a medical professional for accurate diagnosis.
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
