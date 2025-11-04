import logging
from typing import Optional
from .base_rule import DecisionRule
from src.Constant.constant import Constant

logger = logging.getLogger(__name__)


class HighRiskRejectionRule(DecisionRule):

    def evaluate(self, application_data: dict) -> Optional[str]:
        cibil_score = application_data.get("cibil_score")

        logger.info(
            f"Start Evaluating Loan Application Status for HighRiskRule for application_id : "
            f"{application_data.get("application_id")}")

        if cibil_score is None:
            return None

        if cibil_score < Constant.MINIMUM_CIBIL_SCORE:
            return "REJECTED"

        return None

    def get_rule_name(self) -> str:
        return "HighRiskRejectionRule"
