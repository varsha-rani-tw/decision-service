import logging

from dependency_injector.wiring import inject, Provide
from fastapi import Depends, HTTPException, APIRouter
from pydantic import BaseModel, Field
from src.service.decision_service import DecisionService
from src.container import Container

logger = logging.getLogger(__name__)
router = APIRouter(tags=["cibil-score"])


class LoanApplicationRequest(BaseModel):

    application_id: int = Field(..., description="Unique application identifier")
    cibil_score: int = Field(..., ge=300, le=900, description="CIBIL score must be between 300 and 900")
    monthly_income_inr: float = Field(..., gt=0, description="Monthly income in INR must be greater than 0")
    loan_amount_inr: float = Field(..., gt=0, description="Loan amount in INR must be greater than 0")


@router.post("/loan-application-status")
@inject
async def simulate_loan_status(
    application_data: LoanApplicationRequest,
    decision_service: DecisionService = Depends(Provide[Container.decision_service])
):
    application_dict = application_data.model_dump()

    logger.info(f"Start Calculating Loan Application Status for this application_id : {application_dict.get("application_id")}")
    decision_service.make_decision(application_dict)
    








