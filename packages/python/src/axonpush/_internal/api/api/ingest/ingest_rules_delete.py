from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.delete_ingest_rule_output_body import DeleteIngestRuleOutputBody
from ...models.error_model import ErrorModel
from ...types import UNSET, Response


def _get_kwargs(
    app_id: str,
    rule_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/apps/{app_id}/ingest-rules/{rule_id}".format(
            app_id=quote(str(app_id), safe=""),
            rule_id=quote(str(rule_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DeleteIngestRuleOutputBody | ErrorModel:
    if response.is_success:
        response_200 = DeleteIngestRuleOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DeleteIngestRuleOutputBody | ErrorModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=None
        if response.is_success and not response.content
        else _parse_response(client=client, response=response),
    )


def sync_detailed(
    app_id: str,
    rule_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[DeleteIngestRuleOutputBody | ErrorModel]:
    """Delete an ingest rule and its counters

    Args:
        app_id (str):
        rule_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteIngestRuleOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        rule_id=rule_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_id: str,
    rule_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> DeleteIngestRuleOutputBody | ErrorModel | None:
    """Delete an ingest rule and its counters

    Args:
        app_id (str):
        rule_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteIngestRuleOutputBody | ErrorModel
    """

    return sync_detailed(
        app_id=app_id,
        rule_id=rule_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    app_id: str,
    rule_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[DeleteIngestRuleOutputBody | ErrorModel]:
    """Delete an ingest rule and its counters

    Args:
        app_id (str):
        rule_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteIngestRuleOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        rule_id=rule_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_id: str,
    rule_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> DeleteIngestRuleOutputBody | ErrorModel | None:
    """Delete an ingest rule and its counters

    Args:
        app_id (str):
        rule_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteIngestRuleOutputBody | ErrorModel
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            rule_id=rule_id,
            client=client,
        )
    ).parsed
