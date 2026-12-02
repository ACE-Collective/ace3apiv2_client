import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.catalog_test_page import CatalogTestPage
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    f: list[str] | Unset = UNSET,
    changed_since: datetime.datetime | None | Unset = UNSET,
    cursor: None | str | Unset = UNSET,
    limit: int | Unset = 100,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_f: list[str] | Unset = UNSET
    if not isinstance(f, Unset):
        json_f = f

    params["f"] = json_f

    json_changed_since: None | str | Unset
    if isinstance(changed_since, Unset):
        json_changed_since = UNSET
    elif isinstance(changed_since, datetime.datetime):
        json_changed_since = changed_since.isoformat()
    else:
        json_changed_since = changed_since
    params["changed_since"] = json_changed_since

    json_cursor: None | str | Unset
    if isinstance(cursor, Unset):
        json_cursor = UNSET
    else:
        json_cursor = cursor
    params["cursor"] = json_cursor

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/svs/tests/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CatalogTestPage | HTTPValidationError | None:
    if response.status_code == 200:
        response_200 = CatalogTestPage.from_dict(response.json())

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
) -> Response[CatalogTestPage | HTTPValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    f: list[str] | Unset = UNSET,
    changed_since: datetime.datetime | None | Unset = UNSET,
    cursor: None | str | Unset = UNSET,
    limit: int | Unset = 100,
) -> Response[CatalogTestPage | HTTPValidationError]:
    """List Tests

     The catalog's tests by technique, then name. Follow next_cursor, with the same filters,
    until it is null.

    Args:
        f (list[str] | Unset): a filter in the share-link encoding (`[!]slug:v1,v2`) with the
            tests screen's slugs: technique (T1059 also finds its sub-techniques), name, platform,
            executor, repository, removed, excluded (see docs/SVS_API.md); repeat for more. Filters
            are ANDed, the values of one ORed.
        changed_since (datetime.datetime | None | Unset): only tests added, changed or removed at
            or after this time (UTC if no offset is given)
        cursor (None | str | Unset): the next_cursor of the previous page
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CatalogTestPage | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        f=f,
        changed_since=changed_since,
        cursor=cursor,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    f: list[str] | Unset = UNSET,
    changed_since: datetime.datetime | None | Unset = UNSET,
    cursor: None | str | Unset = UNSET,
    limit: int | Unset = 100,
) -> CatalogTestPage | HTTPValidationError | None:
    """List Tests

     The catalog's tests by technique, then name. Follow next_cursor, with the same filters,
    until it is null.

    Args:
        f (list[str] | Unset): a filter in the share-link encoding (`[!]slug:v1,v2`) with the
            tests screen's slugs: technique (T1059 also finds its sub-techniques), name, platform,
            executor, repository, removed, excluded (see docs/SVS_API.md); repeat for more. Filters
            are ANDed, the values of one ORed.
        changed_since (datetime.datetime | None | Unset): only tests added, changed or removed at
            or after this time (UTC if no offset is given)
        cursor (None | str | Unset): the next_cursor of the previous page
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CatalogTestPage | HTTPValidationError
    """

    return sync_detailed(
        client=client,
        f=f,
        changed_since=changed_since,
        cursor=cursor,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    f: list[str] | Unset = UNSET,
    changed_since: datetime.datetime | None | Unset = UNSET,
    cursor: None | str | Unset = UNSET,
    limit: int | Unset = 100,
) -> Response[CatalogTestPage | HTTPValidationError]:
    """List Tests

     The catalog's tests by technique, then name. Follow next_cursor, with the same filters,
    until it is null.

    Args:
        f (list[str] | Unset): a filter in the share-link encoding (`[!]slug:v1,v2`) with the
            tests screen's slugs: technique (T1059 also finds its sub-techniques), name, platform,
            executor, repository, removed, excluded (see docs/SVS_API.md); repeat for more. Filters
            are ANDed, the values of one ORed.
        changed_since (datetime.datetime | None | Unset): only tests added, changed or removed at
            or after this time (UTC if no offset is given)
        cursor (None | str | Unset): the next_cursor of the previous page
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CatalogTestPage | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        f=f,
        changed_since=changed_since,
        cursor=cursor,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    f: list[str] | Unset = UNSET,
    changed_since: datetime.datetime | None | Unset = UNSET,
    cursor: None | str | Unset = UNSET,
    limit: int | Unset = 100,
) -> CatalogTestPage | HTTPValidationError | None:
    """List Tests

     The catalog's tests by technique, then name. Follow next_cursor, with the same filters,
    until it is null.

    Args:
        f (list[str] | Unset): a filter in the share-link encoding (`[!]slug:v1,v2`) with the
            tests screen's slugs: technique (T1059 also finds its sub-techniques), name, platform,
            executor, repository, removed, excluded (see docs/SVS_API.md); repeat for more. Filters
            are ANDed, the values of one ORed.
        changed_since (datetime.datetime | None | Unset): only tests added, changed or removed at
            or after this time (UTC if no offset is given)
        cursor (None | str | Unset): the next_cursor of the previous page
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CatalogTestPage | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            client=client,
            f=f,
            changed_since=changed_since,
            cursor=cursor,
            limit=limit,
        )
    ).parsed
