
import { useState, useEffect } from "react";

import CustomerForm from "./components/CustomerForm.jsx";
import PredictionResult from "./components/PredictionResult.jsx";
import PredictionHistory from "./components/PredictionHistory.jsx";

import {
  predictCustomer,
  getPredictions,
} from "./services/api.js";

function App() {
  const [result, setResult] = useState(null);
  const [predictions, setPredictions] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  // Load prediction history
  const loadHistory = async () => {
    try {
      const data = await getPredictions();
      setPredictions(data.predictions || []);
    } catch (err) {
      setError(err.message);
    }
  };

  // Load history when application starts
  useEffect(() => {
    loadHistory();
  }, []);

  // Handle customer prediction
  const handlePredict = async (customerData) => {
    setLoading(true);
    setError("");
    setResult(null);

    try {
      const data = await predictCustomer(customerData);

      setResult(data);

      // Refresh prediction history
      await loadHistory();

    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <h1>Customer Churn Prediction</h1>

      <CustomerForm
        onPredict={handlePredict}
        loading={loading}
      />

      {error && (
        <p>Error: {error}</p>
      )}

      <PredictionResult result={result} />

      <hr />

      <PredictionHistory predictions={predictions} />
    </div>
  );
}

export default App;
