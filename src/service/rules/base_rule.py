from abc import ABC, abstractmethod
from typing import Optional


class DecisionRule(ABC):

    @abstractmethod
    def evaluate(self, application_data: dict) -> Optional[str]:
        pass

    @abstractmethod
    def get_rule_name(self) -> str:
        pass
