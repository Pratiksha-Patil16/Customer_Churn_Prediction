
function PredictionResult({ result }) {
  if (!result) {
    return null;
  }

  const probability = result.churn_probability * 100;

  let riskLabel = "Low";

  if (probability >= 70) {
    riskLabel = "High";
  } else if (probability >= 30) {
    riskLabel = "Medium";
  }

  return (
    <div>
      <h2>Prediction Result</h2>

      <p>
        Churn Probability: {probability.toFixed(2)}%
      </p>

      <p>
        Churn Prediction: {result.churn_prediction}
      </p>

      <p>
        Risk Level: {riskLabel}
      </p>

      <p>
        Model Version: {result.model_version}
      </p>
    </div>
  );
}

export default PredictionResult;
