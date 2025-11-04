"""
Dependency Injection Container
"""
from dependency_injector import containers, providers
from src.service.decision_service import DecisionService
from src.service.rules.high_risk_rule import HighRiskRejectionRule
from src.service.rules.pre_approval_rule import PreApprovalRule
from src.service.rules.manual_review_rule import ManualReviewRule
from src.client.loan_application_client import LoanAllpicationClient


class Container(containers.DeclarativeContainer):
    """
    Dependency injection container for the decision service application.
    """

    # Configuration
    config = providers.Configuration()

    # Rules
    high_risk_rule = providers.Singleton(HighRiskRejectionRule)
    pre_approval_rule = providers.Singleton(PreApprovalRule)
    manual_review_rule = providers.Singleton(ManualReviewRule)

    # API Client
    loan_status_api_client = providers.Singleton(
        LoanAllpicationClient,
        base_url=config.api.base_url,
        timeout=config.api.timeout.as_(float)
    )

    # Services
    decision_service = providers.Factory(
        DecisionService,
        rules=providers.List(
            high_risk_rule,
            pre_approval_rule,
            manual_review_rule,
        ),
        api_client=loan_status_api_client
    )
