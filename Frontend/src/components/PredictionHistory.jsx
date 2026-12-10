
function PredictionHistory({ predictions }) {
  return (
    <div>
      <h2>Recent Predictions</h2>

      {predictions.length === 0 ? (
        <p>No predictions available yet.</p>
      ) : (
        <table border="1" cellPadding="8">
          <thead>
            <tr>
              <th>ID</th>
              <th>Customer ID</th>
              <th>Churn Probability</th>
              <th>Prediction</th>
              <th>Date</th>
            </tr>
          </thead>

          <tbody>
            {predictions.map((item) => (
              <tr key={item.id}>
                <td>{item.id}</td>
                <td>{item.customer_input?.customer_id || "N/A"}</td>
                <td>
                  {(item.prediction_output.churn_probability * 100).toFixed(2)}%
                </td>
                <td>{item.prediction_output.churn_prediction}</td>
                <td>{new Date(item.created_at).toLocaleString()}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}

export default PredictionHistory;

