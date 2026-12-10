
const API_URL = "http://127.0.0.1:8000";

// Send customer details to FastAPI
export async function predictCustomer(customerData) {
  const response = await fetch(`${API_URL}/predict`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(customerData),
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || "Prediction failed");
  }

  return await response.json();
}

// Get the latest 10 predictions
export async function getPredictions() {
  const response = await fetch(`${API_URL}/predictions?limit=10`);

  if (!response.ok) {
    throw new Error("Could not load prediction history");
  }

  return await response.json();
}
