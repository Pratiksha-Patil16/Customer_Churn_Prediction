
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field


class CustomerInput(BaseModel):

    model_config = ConfigDict(extra="forbid")

    customer_id: Optional[str] = None
    gender: Optional[str] = None

    senior_citizen: Optional[int] = Field(
        default=None, ge=0, le=1
    )

    tenure_months: Optional[float] = Field(
        default=None, ge=0, allow_inf_nan=False
    )

    contract: Optional[str] = None
    internet_service: Optional[str] = None

    monthly_charges: Optional[float] = Field(
        default=None, ge=0, allow_inf_nan=False
    )

    total_charges: Optional[float] = Field(
        default=None, ge=0, allow_inf_nan=False
    )

    num_support_calls: Optional[float] = Field(
        default=None, ge=0, allow_inf_nan=False
    )

    late_payments: Optional[float] = Field(
        default=None, ge=0, allow_inf_nan=False
    )

    payment_method: Optional[str] = None
    retention_call_outcome: Optional[str] = None


class PredictionResponse(BaseModel):
    churn_probability: float
    churn_prediction: str
    model_version: str
