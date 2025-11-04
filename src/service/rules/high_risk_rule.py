from typing import Optional
from .base_rule import DecisionRule
from src.Constant.constant import Constant


class HighRiskRejectionRule(DecisionRule):

    def evaluate(self, application_data: dict) -> Optional[str]:
        cibil_score = application_data.get("cibil_score")

        if cibil_score is None:
            return None

        if cibil_score < Constant.MINIMUM_CIBIL_SCORE:
            return "REJECTED"

        return None

    def get_rule_name(self) -> str:
        return "HighRiskRejectionRule"
