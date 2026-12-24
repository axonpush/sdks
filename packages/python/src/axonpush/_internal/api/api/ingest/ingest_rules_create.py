from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_ingest_rule_input_body import CreateIngestRuleInputBody
from ...models.error_model import ErrorModel
from ...models.ingest_rule_dto import IngestRuleDTO
from ...types import UNSET, Response


def _get_kwargs(
    app_id: str,
    *,
    body: CreateIngestRuleInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/apps/{app_id}/ingest-rules".format(
            app_id=quote(str(app_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | IngestRuleDTO:
    if response.is_success:
        response_201 = IngestRuleDTO.from_dict(response.json())

        return response_201

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | IngestRuleDTO]:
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
    *,
    client: AuthenticatedClient | Client,
    body: CreateIngestRuleInputBody,
) -> Response[ErrorModel | IngestRuleDTO]:
    """Drop or sample matching telemetry before it is stored

     The first matching rule, oldest first, decides. Errors, degraded and refused work, and attempts of a
    named job are always stored. A dropped event is lost for good and is answered as accepted. A sample
    rule keeps or drops a trace's matching events together. Changes apply within 15 seconds.

    Args:
        app_id (str):
        body (CreateIngestRuleInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | IngestRuleDTO]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateIngestRuleInputBody,
) -> ErrorModel | IngestRuleDTO | None:
    """Drop or sample matching telemetry before it is stored

     The first matching rule, oldest first, decides. Errors, degraded and refused work, and attempts of a
    named job are always stored. A dropped event is lost for good and is answered as accepted. A sample
    rule keeps or drops a trace's matching events together. Changes apply within 15 seconds.

    Args:
        app_id (str):
        body (CreateIngestRuleInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | IngestRuleDTO
    """

    return sync_detailed(
        app_id=app_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    app_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateIngestRuleInputBody,
) -> Response[ErrorModel | IngestRuleDTO]:
    """Drop or sample matching telemetry before it is stored

     The first matching rule, oldest first, decides. Errors, degraded and refused work, and attempts of a
    named job are always stored. A dropped event is lost for good and is answered as accepted. A sample
    rule keeps or drops a trace's matching events together. Changes apply within 15 seconds.

    Args:
        app_id (str):
        body (CreateIngestRuleInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | IngestRuleDTO]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateIngestRuleInputBody,
) -> ErrorModel | IngestRuleDTO | None:
    """Drop or sample matching telemetry before it is stored

     The first matching rule, oldest first, decides. Errors, degraded and refused work, and attempts of a
    named job are always stored. A dropped event is lost for good and is answered as accepted. A sample
    rule keeps or drops a trace's matching events together. Changes apply within 15 seconds.

    Args:
        app_id (str):
        body (CreateIngestRuleInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | IngestRuleDTO
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            client=client,
            body=body,
        )
    ).parsed
