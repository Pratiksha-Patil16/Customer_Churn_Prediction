
import { useState } from "react";

function CustomerForm({ onPredict, loading }) {
  const [formData, setFormData] = useState({
    gender: "",
    senior_citizen: "",
    tenure_months: "",
    contract: "",
    internet_service: "",
    monthly_charges: "",
    total_charges: "",
    num_support_calls: "",
    late_payments: "",
    payment_method: "",
  });

  const handleChange = (e) => {
    const { name, value } = e.target;

    setFormData({
      ...formData,
      [name]: value,
    });
  };

  const handleSubmit = (e) => {
    e.preventDefault();

    const numericFields = [
      "senior_citizen",
      "tenure_months",
      "monthly_charges",
      "total_charges",
      "num_support_calls",
      "late_payments",
    ];

    const customerData = { ...formData };

    numericFields.forEach((field) => {
      customerData[field] =
        customerData[field] === ""
          ? null
          : Number(customerData[field]);
    });

    Object.keys(customerData).forEach((field) => {
      if (customerData[field] === "") {
        customerData[field] = null;
      }
    });

    onPredict(customerData);
  };

  return (
    <div>
      <h2>Enter Customer Details</h2>

      <form onSubmit={handleSubmit}>
        <label>Gender</label>
        <select name="gender" value={formData.gender} onChange={handleChange}>
          <option value="">Select Gender</option>
          <option value="Male">Male</option>
          <option value="Female">Female</option>
        </select>

        <br /><br />

        <label>Senior Citizen (0 = No, 1 = Yes)</label>
        <input
          type="number"
          name="senior_citizen"
          min="0"
          max="1"
          value={formData.senior_citizen}
          onChange={handleChange}
        />

        <br /><br />

        <label>Tenure (Months)</label>
        <input
          type="number"
          name="tenure_months"
          min="0"
          value={formData.tenure_months}
          onChange={handleChange}
        />

        <br /><br />

        <label>Contract</label>
        <select name="contract" value={formData.contract} onChange={handleChange}>
          <option value="">Select Contract</option>
          <option value="Month-to-month">Month-to-month</option>
          <option value="One year">One year</option>
          <option value="Two year">Two year</option>
        </select>

        <br /><br />

        <label>Internet Service</label>
        <select
          name="internet_service"
          value={formData.internet_service}
          onChange={handleChange}
        >
          <option value="">Select Internet Service</option>
          <option value="Fiber optic">Fiber optic</option>
          <option value="DSL">DSL</option>
          <option value="None">None</option>
        </select>

        <br /><br />

        <label>Monthly Charges</label>
        <input
          type="number"
          name="monthly_charges"
          min="0"
          step="0.01"
          value={formData.monthly_charges}
          onChange={handleChange}
        />

        <br /><br />

        <label>Total Charges</label>
        <input
          type="number"
          name="total_charges"
          min="0"
          step="0.01"
          value={formData.total_charges}
          onChange={handleChange}
        />

        <br /><br />

        <label>Support Calls</label>
        <input
          type="number"
          name="num_support_calls"
          min="0"
          value={formData.num_support_calls}
          onChange={handleChange}
        />

        <br /><br />

        <label>Late Payments</label>
        <input
          type="number"
          name="late_payments"
          min="0"
          value={formData.late_payments}
          onChange={handleChange}
        />

        <br /><br />

        <label>Payment Method</label>
        <select
          name="payment_method"
          value={formData.payment_method}
          onChange={handleChange}
        >
          <option value="">Select Payment Method</option>
          <option value="Credit card">Credit card</option>
          <option value="Bank transfer">Bank transfer</option>
          <option value="Cash">Cash</option>
          <option value="UPI">UPI</option>
        </select>

        <br /><br />

        <button type="submit" disabled={loading}>
          {loading ? "Predicting..." : "Predict Churn"}
        </button>
      </form>
    </div>
  );
}

export default CustomerForm;
