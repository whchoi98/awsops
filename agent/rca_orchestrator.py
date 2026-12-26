import os
from contextlib import ExitStack

from rca.tools import BoundedTools
from rca.controller import run_rca
from rca.reasoning import label_node


def _open_clients(stack, keys):
    from strands.tools.mcp.mcp_client import MCPClient
    from agent import GATEWAYS, create_gateway_transport

    clients = {}
    for key in keys:
        gateway_url = GATEWAYS.get(key)
        if not gateway_url:
            continue

        client = MCPClient(lambda url=gateway_url: create_gateway_transport(url))
        stack.enter_context(client)
        clients[key] = client
    return clients


def _bedrock_invoke(prompt):
    import boto3
    import json

    client = boto3.client(
        "bedrock-runtime",
        region_name=os.environ.get("AWS_REGION", "ap-northeast-2"),
    )
    response = client.invoke_model(
        # Moved off the sonnet-4-6 pin. Sonnet 5.6 rejects `temperature` with a
        # ValidationException (see agent.py's MODEL_ID + hotfix c30ac9e7), so the ADR-038
        # temperature=0 is gone on this path; effort=low keeps the one-word label short.
        # Going back to a temperature-accepting model means restoring temperature=0.
        modelId="global.anthropic.claude-sonnet-5-6",
        contentType="application/json",
        accept="application/json",
        body=json.dumps(
            {
                "anthropic_version": "bedrock-2023-05-31",
                "max_tokens": 2048,  # reasoning counts toward the cap
                "output_config": {"effort": "low"},
                "messages": [
                    {"role": "user", "content": [{"type": "text", "text": prompt}]}
                ],
            }
        ),
    )
    body = json.loads(response["body"].read())
    return "\n".join(
        part.get("text", "")
        for part in body.get("content", [])
        if part.get("type") == "text"
    )


def handle_rca(payload) -> dict:
    if os.environ.get("RCA_ORCHESTRATOR_ENABLED") != "true":
        return {"disabled": True}

    incident_id = payload.get("incident_id")
    failing_entity = payload.get("failing_entity")
    if not incident_id or not failing_entity:
        return {"error": "incident_id and failing_entity required"}

    with ExitStack() as stack:
        clients = _open_clients(stack, ("ops", "monitoring"))
        tools = BoundedTools(clients)
        edges = tools.topology_edges()
        result = run_rca(
            failing_entity,
            edges,
            gather_evidence=tools.gather,
            label=lambda n, ev: label_node(n, ev, _bedrock_invoke),
        )

    return {
        "incident_id": incident_id,
        "rca": result,
        "root_causes": result["root_causes"],
        "node_count": len(result["nodes"]),
    }
