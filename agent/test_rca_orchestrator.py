"""Unit tests for rca_orchestrator.py's _bedrock_invoke request body.

Run from this directory:  cd agent && python3 -m unittest test_rca_orchestrator
"""
import json
import unittest
from unittest.mock import MagicMock, patch

import rca_orchestrator


class BedrockInvokeRequestBodyTest(unittest.TestCase):
    def _invoke_and_capture_body(self):
        fake_response = {"body": MagicMock(read=lambda: json.dumps({"content": []}).encode())}
        fake_client = MagicMock(invoke_model=MagicMock(return_value=fake_response))
        with patch("boto3.client", return_value=fake_client):
            rca_orchestrator._bedrock_invoke("prompt text")
        _, kwargs = fake_client.invoke_model.call_args
        return kwargs["modelId"], json.loads(kwargs["body"])

    def test_sonnet_5_6_without_sampling_params(self):
        # Sonnet 5.6 rejects temperature/top_p/top_k outright (ValidationException — see agent.py's
        # MODEL_ID + hotfix c30ac9e7), so the request must not carry them. It also reasons before
        # answering, so the cap needs room for more than the short JSON label.
        model_id, body = self._invoke_and_capture_body()
        self.assertEqual(model_id, "global.anthropic.claude-sonnet-5-6")
        for param in ("temperature", "top_p", "top_k"):
            self.assertNotIn(param, body)
        self.assertEqual(body["output_config"], {"effort": "low"})
        self.assertGreaterEqual(body["max_tokens"], 1024)


if __name__ == "__main__":
    unittest.main()
