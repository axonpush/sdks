from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.deployment_apply_input_body import DeploymentApplyInputBody
from ...models.error_model import ErrorModel
from ...models.workflow_deployment import WorkflowDeployment
from ...types import UNSET, Response, Unset


def _get_kwargs(
    workspace_id: str,
    workflow: str,
    *,
    body: DeploymentApplyInputBody,
    environment: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["environment"] = environment

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/workspaces/{workspace_id}/workflows/deployments/{workflow}".format(
            workspace_id=quote(str(workspace_id), safe=""),
            workflow=quote(str(workflow), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | WorkflowDeployment:
    if response.is_success:
        response_200 = WorkflowDeployment.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | WorkflowDeployment]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=None
        if response.is_success and not response.content
        else _parse_response(client=client, response=response),
    )


def sync_detailed(
    workspace_id: str,
    workflow: str,
    *,
    client: AuthenticatedClient | Client,
    body: DeploymentApplyInputBody,
    environment: str | Unset = UNSET,
) -> Response[ErrorModel | WorkflowDeployment]:
    """Atomically publish, activate and bind a reviewed workflow deployment

    Args:
        workspace_id (str):
        workflow (str):
        environment (str | Unset):
        body (DeploymentApplyInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | WorkflowDeployment]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        workflow=workflow,
        body=body,
        environment=environment,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    workspace_id: str,
    workflow: str,
    *,
    client: AuthenticatedClient | Client,
    body: DeploymentApplyInputBody,
    environment: str | Unset = UNSET,
) -> ErrorModel | WorkflowDeployment | None:
    """Atomically publish, activate and bind a reviewed workflow deployment

    Args:
        workspace_id (str):
        workflow (str):
        environment (str | Unset):
        body (DeploymentApplyInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | WorkflowDeployment
    """

    return sync_detailed(
        workspace_id=workspace_id,
        workflow=workflow,
        client=client,
        body=body,
        environment=environment,
    ).parsed


async def asyncio_detailed(
    workspace_id: str,
    workflow: str,
    *,
    client: AuthenticatedClient | Client,
    body: DeploymentApplyInputBody,
    environment: str | Unset = UNSET,
) -> Response[ErrorModel | WorkflowDeployment]:
    """Atomically publish, activate and bind a reviewed workflow deployment

    Args:
        workspace_id (str):
        workflow (str):
        environment (str | Unset):
        body (DeploymentApplyInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | WorkflowDeployment]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        workflow=workflow,
        body=body,
        environment=environment,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    workspace_id: str,
    workflow: str,
    *,
    client: AuthenticatedClient | Client,
    body: DeploymentApplyInputBody,
    environment: str | Unset = UNSET,
) -> ErrorModel | WorkflowDeployment | None:
    """Atomically publish, activate and bind a reviewed workflow deployment

    Args:
        workspace_id (str):
        workflow (str):
        environment (str | Unset):
        body (DeploymentApplyInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | WorkflowDeployment
    """

    return (
        await asyncio_detailed(
            workspace_id=workspace_id,
            workflow=workflow,
            client=client,
            body=body,
            environment=environment,
        )
    ).parsed
