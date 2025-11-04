from typing import List, Dict
from .rules.base_rule import DecisionRule
from .rules.high_risk_rule import HighRiskRejectionRule
from .rules.pre_approval_rule import PreApprovalRule
from .rules.manual_review_rule import ManualReviewRule


class DecisionService:


    def __init__(self, rules: List[DecisionRule] = None):

        if rules is None:

            self.rules = [
                HighRiskRejectionRule(),
                PreApprovalRule(),
                ManualReviewRule(),
            ]
        else:
            self.rules = rules

    def make_decision(self, application_data: dict) -> Dict[str, str]:

        application_id = application_data.get("application_id")
        cibil_score = application_data.get("cibil_score")

        for rule in self.rules:
            decision = rule.evaluate(application_data)

            if decision is not None:
                result = {
                    "application_id": application_id,
                    "status": decision,
                    "cibil_score": cibil_score,
                    "rule_applied": rule.get_rule_name()
                }
                print(f"Decision made: {rule.get_rule_name()} -> {decision} "
                      f"for application {application_id}")
                return result

        result = {
            "application_id": application_id,
            "status": "MANUAL_REVIEW",
            "cibil_score": cibil_score,
            "rule_applied": "DefaultFallback"
        }
        print(f"Warning: No rule applied for application {application_id}, "
              f"defaulting to MANUAL_REVIEW")
        return result

    def add_rule(self, rule: DecisionRule):
            self.rules.append(rule)


    def get_rules(self) -> List[str]:
        return [rule.get_rule_name() for rule in self.rules]
