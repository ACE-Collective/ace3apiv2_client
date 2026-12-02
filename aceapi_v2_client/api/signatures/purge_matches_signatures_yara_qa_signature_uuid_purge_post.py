from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.qa_purge_request import QAPurgeRequest
from ...models.qa_purge_result import QAPurgeResult
from ...types import Response


def _get_kwargs(
    signature_uuid: str,
    *,
    body: QAPurgeRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/signatures/yara-qa/{signature_uuid}/purge".format(
            signature_uuid=quote(str(signature_uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | QAPurgeResult | None:
    if response.status_code == 200:
        response_200 = QAPurgeResult.from_dict(response.json())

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
) -> Response[HTTPValidationError | QAPurgeResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    signature_uuid: str,
    *,
    client: AuthenticatedClient,
    body: QAPurgeRequest,
) -> Response[HTTPValidationError | QAPurgeResult]:
    """Purge Matches

     Purge stored files of one signature: every file of the given versions, or the given
    matches (at most yara_qa.max_bulk_download_files). Removes only YARA QA rows and their holds in
    the yara_qa pool; a file another rule or version still holds stays. A purged file that
    matches again is stored again.

    Args:
        signature_uuid (str):
        body (QAPurgeRequest): What to purge from one signature: whole versions, or chosen files.
            Exactly one of the two.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | QAPurgeResult]
    """

    kwargs = _get_kwargs(
        signature_uuid=signature_uuid,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    signature_uuid: str,
    *,
    client: AuthenticatedClient,
    body: QAPurgeRequest,
) -> HTTPValidationError | QAPurgeResult | None:
    """Purge Matches

     Purge stored files of one signature: every file of the given versions, or the given
    matches (at most yara_qa.max_bulk_download_files). Removes only YARA QA rows and their holds in
    the yara_qa pool; a file another rule or version still holds stays. A purged file that
    matches again is stored again.

    Args:
        signature_uuid (str):
        body (QAPurgeRequest): What to purge from one signature: whole versions, or chosen files.
            Exactly one of the two.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | QAPurgeResult
    """

    return sync_detailed(
        signature_uuid=signature_uuid,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    signature_uuid: str,
    *,
    client: AuthenticatedClient,
    body: QAPurgeRequest,
) -> Response[HTTPValidationError | QAPurgeResult]:
    """Purge Matches

     Purge stored files of one signature: every file of the given versions, or the given
    matches (at most yara_qa.max_bulk_download_files). Removes only YARA QA rows and their holds in
    the yara_qa pool; a file another rule or version still holds stays. A purged file that
    matches again is stored again.

    Args:
        signature_uuid (str):
        body (QAPurgeRequest): What to purge from one signature: whole versions, or chosen files.
            Exactly one of the two.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | QAPurgeResult]
    """

    kwargs = _get_kwargs(
        signature_uuid=signature_uuid,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    signature_uuid: str,
    *,
    client: AuthenticatedClient,
    body: QAPurgeRequest,
) -> HTTPValidationError | QAPurgeResult | None:
    """Purge Matches

     Purge stored files of one signature: every file of the given versions, or the given
    matches (at most yara_qa.max_bulk_download_files). Removes only YARA QA rows and their holds in
    the yara_qa pool; a file another rule or version still holds stays. A purged file that
    matches again is stored again.

    Args:
        signature_uuid (str):
        body (QAPurgeRequest): What to purge from one signature: whole versions, or chosen files.
            Exactly one of the two.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | QAPurgeResult
    """

    return (
        await asyncio_detailed(
            signature_uuid=signature_uuid,
            client=client,
            body=body,
        )
    ).parsed
