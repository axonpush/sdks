from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.insight_dto import InsightDTO
from ...models.update_insight_input_body import UpdateInsightInputBody
from ...types import UNSET, Response


def _get_kwargs(
    insight_id: str,
    *,
    body: UpdateInsightInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/insights/{insight_id}".format(
            insight_id=quote(str(insight_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | InsightDTO:
    if response.is_success:
        response_200 = InsightDTO.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | InsightDTO]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=None
        if response.is_success and not response.content
        else _parse_response(client=client, response=response),
    )


def sync_detailed(
    insight_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateInsightInputBody,
) -> Response[ErrorModel | InsightDTO]:
    """Acknowledge, ignore, resolve or reopen an insight

    Args:
        insight_id (str):
        body (UpdateInsightInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | InsightDTO]
    """

    kwargs = _get_kwargs(
        insight_id=insight_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    insight_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateInsightInputBody,
) -> ErrorModel | InsightDTO | None:
    """Acknowledge, ignore, resolve or reopen an insight

    Args:
        insight_id (str):
        body (UpdateInsightInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | InsightDTO
    """

    return sync_detailed(
        insight_id=insight_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    insight_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateInsightInputBody,
) -> Response[ErrorModel | InsightDTO]:
    """Acknowledge, ignore, resolve or reopen an insight

    Args:
        insight_id (str):
        body (UpdateInsightInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | InsightDTO]
    """

    kwargs = _get_kwargs(
        insight_id=insight_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    insight_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateInsightInputBody,
) -> ErrorModel | InsightDTO | None:
    """Acknowledge, ignore, resolve or reopen an insight

    Args:
        insight_id (str):
        body (UpdateInsightInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | InsightDTO
    """

    return (
        await asyncio_detailed(
            insight_id=insight_id,
            client=client,
            body=body,
        )
    ).parsed
