from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.message_ids_request import MessageIdsRequest
from ...types import Response


def _get_kwargs(
    *,
    body: MessageIdsRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/email/archive/download",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | str | None:
    if response.status_code == 200:
        response_200 = cast(str, response.content)
        return response_200

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[HTTPValidationError | str]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: MessageIdsRequest,
) -> Response[HTTPValidationError | str]:
    """Download Archived Emails

     Download every archived email of each Message-ID, with a manifest, as one zip encrypted with
    password 'infected'.

    Each Message-ID's emails are in a directory of their own. The manifest lists them, and every
    Message-ID it has no email for, with why. Limited to email_archive.max_bulk_download_files
    emails and email_archive.max_bulk_download_bytes bytes (413 past either).

    Args:
        body (MessageIdsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | str]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: MessageIdsRequest,
) -> HTTPValidationError | str | None:
    """Download Archived Emails

     Download every archived email of each Message-ID, with a manifest, as one zip encrypted with
    password 'infected'.

    Each Message-ID's emails are in a directory of their own. The manifest lists them, and every
    Message-ID it has no email for, with why. Limited to email_archive.max_bulk_download_files
    emails and email_archive.max_bulk_download_bytes bytes (413 past either).

    Args:
        body (MessageIdsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | str
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: MessageIdsRequest,
) -> Response[HTTPValidationError | str]:
    """Download Archived Emails

     Download every archived email of each Message-ID, with a manifest, as one zip encrypted with
    password 'infected'.

    Each Message-ID's emails are in a directory of their own. The manifest lists them, and every
    Message-ID it has no email for, with why. Limited to email_archive.max_bulk_download_files
    emails and email_archive.max_bulk_download_bytes bytes (413 past either).

    Args:
        body (MessageIdsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | str]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: MessageIdsRequest,
) -> HTTPValidationError | str | None:
    """Download Archived Emails

     Download every archived email of each Message-ID, with a manifest, as one zip encrypted with
    password 'infected'.

    Each Message-ID's emails are in a directory of their own. The manifest lists them, and every
    Message-ID it has no email for, with why. Limited to email_archive.max_bulk_download_files
    emails and email_archive.max_bulk_download_bytes bytes (413 past either).

    Args:
        body (MessageIdsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | str
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
