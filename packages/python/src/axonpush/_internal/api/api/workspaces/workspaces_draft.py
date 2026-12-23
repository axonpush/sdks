from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.activity_draft_view import ActivityDraftView
from ...models.error_model import ErrorModel
from ...types import UNSET, Response


def _get_kwargs(
    workspace_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/workspaces/{workspace_id}/draft".format(
            workspace_id=quote(str(workspace_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ActivityDraftView | ErrorModel:
    if response.is_success:
        response_200 = ActivityDraftView.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ActivityDraftView | ErrorModel]:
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
    *,
    client: AuthenticatedClient | Client,
) -> Response[ActivityDraftView | ErrorModel]:
    """Read the shared draft of the workspace spec (created from the active spec on first read)

     The draft is shared by the dashboard and coding agents. Edit it with workspaces.applyDraftOps,
    review with workspaces.draftChanges and activate with workspaces.activateDraft. Call
    workspaces.describe first to learn the format.

    Args:
        workspace_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ActivityDraftView | ErrorModel]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ActivityDraftView | ErrorModel | None:
    """Read the shared draft of the workspace spec (created from the active spec on first read)

     The draft is shared by the dashboard and coding agents. Edit it with workspaces.applyDraftOps,
    review with workspaces.draftChanges and activate with workspaces.activateDraft. Call
    workspaces.describe first to learn the format.

    Args:
        workspace_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ActivityDraftView | ErrorModel
    """

    return sync_detailed(
        workspace_id=workspace_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ActivityDraftView | ErrorModel]:
    """Read the shared draft of the workspace spec (created from the active spec on first read)

     The draft is shared by the dashboard and coding agents. Edit it with workspaces.applyDraftOps,
    review with workspaces.draftChanges and activate with workspaces.activateDraft. Call
    workspaces.describe first to learn the format.

    Args:
        workspace_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ActivityDraftView | ErrorModel]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ActivityDraftView | ErrorModel | None:
    """Read the shared draft of the workspace spec (created from the active spec on first read)

     The draft is shared by the dashboard and coding agents. Edit it with workspaces.applyDraftOps,
    review with workspaces.draftChanges and activate with workspaces.activateDraft. Call
    workspaces.describe first to learn the format.

    Args:
        workspace_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ActivityDraftView | ErrorModel
    """

    return (
        await asyncio_detailed(
            workspace_id=workspace_id,
            client=client,
        )
    ).parsed
