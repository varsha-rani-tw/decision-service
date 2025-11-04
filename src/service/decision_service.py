from typing import List, Dict, Optional
import logging
from .rules.base_rule import DecisionRule
from .rules.high_risk_rule import HighRiskRejectionRule
from .rules.pre_approval_rule import PreApprovalRule
from .rules.manual_review_rule import ManualReviewRule
from ..client.loan_application_client import LoanAllpicationClient

logger = logging.getLogger(__name__)


class DecisionService:


    def __init__(self, rules: List[DecisionRule] = None, api_client: Optional[LoanAllpicationClient] = None):

        if rules is None:

            self.rules = [
                HighRiskRejectionRule(),
                PreApprovalRule(),
                ManualReviewRule(),
            ]
        else:
            self.rules = rules

        self.api_client = api_client

    def make_decision(self, application_data: dict):

        application_id = application_data.get("application_id")
        cibil_score = application_data.get("cibil_score")

        for rule in self.rules:
            decision = rule.evaluate(application_data)

            if decision is not None:
                result = {
                    "application_id": application_id,
                    "status": decision,
                    "cibil_score": cibil_score,
                }
                logger.info(f"Decision made: {rule.get_rule_name()} -> {decision} "
                           f"for application {application_id}")

                if self.api_client:
                    try:
                        self.api_client.update_application_status(result)
                    except Exception as e:
                        logger.warning(f"Failed to update application status via API: {str(e)}")

                return result

        result = {
            "application_id": application_id,
            "status": "MANUAL_REVIEW",
            "cibil_score": cibil_score,
        }
        logger.warning(f"No rule applied for application {application_id}, "
                      f"defaulting to MANUAL_REVIEW")

        if self.api_client:
            try:
                self.api_client.update_application_status(result)
            except Exception as e:
                logger.warning(f"Failed to update application status via API: {str(e)}")

    def add_rule(self, rule: DecisionRule):
            self.rules.append(rule)


    def get_rules(self) -> List[str]:
        return [rule.get_rule_name() for rule in self.rules]
