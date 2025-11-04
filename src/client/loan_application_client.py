import httpx
from typing import Dict, Optional
import logging

logger = logging.getLogger(__name__)


class LoanAllpicationClient:

    def __init__(self, base_url: str, timeout: float = 10.0):

        self.base_url = base_url.rstrip('/')
        self.timeout = timeout

    def update_application_status(self, result: Dict[str, str]) -> Optional[Dict]:

        application_id = result.get("application_id")

        if not application_id:
            logger.error("Missing application_id in result dictionary")
            raise ValueError("application_id is required in result dictionary")

        url = f"{self.base_url}/applications/{application_id}/status"

        payload = {
            "status": result.get("status"),
            "cibil_score": result.get("cibil_score"),
        }

        try:
            logger.info(f"Sending status update for application {application_id} to {url}")

            with httpx.Client(timeout=self.timeout) as client:
                response = client.post(url, json=payload)
                response.raise_for_status()

                logger.info(f"Successfully updated status for application {application_id}")
                return response.json()

        except httpx.HTTPStatusError as e:
            logger.error(f"HTTP error updating application {application_id}: {e.response.status_code} - {e.response.text}")
            raise
        except httpx.RequestError as e:
            logger.error(f"Request error updating application {application_id}: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error updating application {application_id}: {str(e)}")
            raise
