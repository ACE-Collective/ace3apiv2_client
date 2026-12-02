import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.tuning_item_page import TuningItemPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    f: list[str] | Unset = UNSET,
    changed_since: datetime.datetime | None | Unset = UNSET,
    tz: str | Unset = "UTC",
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

    params["tz"] = tz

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
        "url": "/signatures/tuning/items",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | TuningItemPage | None:
    if response.status_code == 200:
        response_200 = TuningItemPage.from_dict(response.json())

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
) -> Response[HTTPValidationError | TuningItemPage]:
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
    tz: str | Unset = "UTC",
    cursor: None | str | Unset = UNSET,
    limit: int | Unset = 100,
) -> Response[HTTPValidationError | TuningItemPage]:
    """List Items

     The queue's items by id, with their live and total request counts. Follow next_cursor, with
    the same filters, until it is null.

    Args:
        f (list[str] | Unset): a filter in the share-link encoding (`[!]slug:v1,v2`) with the
            signature tuning screen's slugs: signature, family, state, has_live_requests,
            last_requested, closed; repeat for more. Filters are ANDed, the values of one ORed. With
            none, the open and in-progress items with a live request.
        changed_since (datetime.datetime | None | Unset): only items that changed at or after this
            time (UTC if no offset is given); the pages are then in (updated_at, id) order. At-least-
            once: pass the time the previous pull started. A request going dead when its alert is re-
            dispositioned does not change its item
        tz (str | Unset): the timezone relative date filters (`-7d`, `@d`) resolve in Default:
            'UTC'.
        cursor (None | str | Unset): the next_cursor of the previous page
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | TuningItemPage]
    """

    kwargs = _get_kwargs(
        f=f,
        changed_since=changed_since,
        tz=tz,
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
    tz: str | Unset = "UTC",
    cursor: None | str | Unset = UNSET,
    limit: int | Unset = 100,
) -> HTTPValidationError | TuningItemPage | None:
    """List Items

     The queue's items by id, with their live and total request counts. Follow next_cursor, with
    the same filters, until it is null.

    Args:
        f (list[str] | Unset): a filter in the share-link encoding (`[!]slug:v1,v2`) with the
            signature tuning screen's slugs: signature, family, state, has_live_requests,
            last_requested, closed; repeat for more. Filters are ANDed, the values of one ORed. With
            none, the open and in-progress items with a live request.
        changed_since (datetime.datetime | None | Unset): only items that changed at or after this
            time (UTC if no offset is given); the pages are then in (updated_at, id) order. At-least-
            once: pass the time the previous pull started. A request going dead when its alert is re-
            dispositioned does not change its item
        tz (str | Unset): the timezone relative date filters (`-7d`, `@d`) resolve in Default:
            'UTC'.
        cursor (None | str | Unset): the next_cursor of the previous page
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | TuningItemPage
    """

    return sync_detailed(
        client=client,
        f=f,
        changed_since=changed_since,
        tz=tz,
        cursor=cursor,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    f: list[str] | Unset = UNSET,
    changed_since: datetime.datetime | None | Unset = UNSET,
    tz: str | Unset = "UTC",
    cursor: None | str | Unset = UNSET,
    limit: int | Unset = 100,
) -> Response[HTTPValidationError | TuningItemPage]:
    """List Items

     The queue's items by id, with their live and total request counts. Follow next_cursor, with
    the same filters, until it is null.

    Args:
        f (list[str] | Unset): a filter in the share-link encoding (`[!]slug:v1,v2`) with the
            signature tuning screen's slugs: signature, family, state, has_live_requests,
            last_requested, closed; repeat for more. Filters are ANDed, the values of one ORed. With
            none, the open and in-progress items with a live request.
        changed_since (datetime.datetime | None | Unset): only items that changed at or after this
            time (UTC if no offset is given); the pages are then in (updated_at, id) order. At-least-
            once: pass the time the previous pull started. A request going dead when its alert is re-
            dispositioned does not change its item
        tz (str | Unset): the timezone relative date filters (`-7d`, `@d`) resolve in Default:
            'UTC'.
        cursor (None | str | Unset): the next_cursor of the previous page
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | TuningItemPage]
    """

    kwargs = _get_kwargs(
        f=f,
        changed_since=changed_since,
        tz=tz,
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
    tz: str | Unset = "UTC",
    cursor: None | str | Unset = UNSET,
    limit: int | Unset = 100,
) -> HTTPValidationError | TuningItemPage | None:
    """List Items

     The queue's items by id, with their live and total request counts. Follow next_cursor, with
    the same filters, until it is null.

    Args:
        f (list[str] | Unset): a filter in the share-link encoding (`[!]slug:v1,v2`) with the
            signature tuning screen's slugs: signature, family, state, has_live_requests,
            last_requested, closed; repeat for more. Filters are ANDed, the values of one ORed. With
            none, the open and in-progress items with a live request.
        changed_since (datetime.datetime | None | Unset): only items that changed at or after this
            time (UTC if no offset is given); the pages are then in (updated_at, id) order. At-least-
            once: pass the time the previous pull started. A request going dead when its alert is re-
            dispositioned does not change its item
        tz (str | Unset): the timezone relative date filters (`-7d`, `@d`) resolve in Default:
            'UTC'.
        cursor (None | str | Unset): the next_cursor of the previous page
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | TuningItemPage
    """

    return (
        await asyncio_detailed(
            client=client,
            f=f,
            changed_since=changed_since,
            tz=tz,
            cursor=cursor,
            limit=limit,
        )
    ).parsed
