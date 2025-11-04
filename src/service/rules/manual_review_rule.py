from typing import Optional
from .base_rule import DecisionRule
from src.Constant.constant import Constant


class ManualReviewRule(DecisionRule):

    def evaluate(self, application_data: dict) -> Optional[str]:

        cibil_score = application_data.get("cibil_score")
        monthly_income = application_data.get("monthly_income_inr")
        loan_amount = application_data.get("loan_amount_inr")

        if any(x is None for x in [cibil_score, monthly_income, loan_amount]):
            return None

        if cibil_score < Constant.MINIMUM_CIBIL_SCORE:
            return None

        required_monthly_income = loan_amount / Constant.LOAN_TENURE_MONTHS

        if monthly_income <= required_monthly_income:
            return "MANUAL_REVIEW"

        return None

    def get_rule_name(self) -> str:
        return "ManualReviewRule"
