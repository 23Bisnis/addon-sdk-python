from http import HTTPStatus
from typing import Any, Dict, Optional, Union, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.append_transaction_note_body import AppendTransactionNoteBody
from ...models.append_transaction_note_response_200 import AppendTransactionNoteResponse200
from ...types import Response


def _get_kwargs(
    id: int,
    *,
    body: AppendTransactionNoteBody,
    idempotency_key: str,
) -> Dict[str, Any]:
    headers: Dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: Dict[str, Any] = {
        "method": "post",
        "url": f"/v2/addons/transactions/{id}/notes",
    }

    _body = body.to_dict()

    _kwargs["json"] = _body
    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Union[Any, AppendTransactionNoteResponse200]]:
    if response.status_code == 200:
        response_200 = AppendTransactionNoteResponse200.from_dict(response.json())

        return response_200
    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400
    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401
    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404
    if response.status_code == 413:
        response_413 = cast(Any, None)
        return response_413
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union[Any, AppendTransactionNoteResponse200]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: int,
    *,
    client: Union[AuthenticatedClient, Client],
    body: AppendTransactionNoteBody,
    idempotency_key: str,
) -> Response[Union[Any, AppendTransactionNoteResponse200]]:
    """Append a note to a transaction (scope transaction.write).

    Args:
        id (int):
        idempotency_key (str):
        body (AppendTransactionNoteBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, AppendTransactionNoteResponse200]]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: int,
    *,
    client: Union[AuthenticatedClient, Client],
    body: AppendTransactionNoteBody,
    idempotency_key: str,
) -> Optional[Union[Any, AppendTransactionNoteResponse200]]:
    """Append a note to a transaction (scope transaction.write).

    Args:
        id (int):
        idempotency_key (str):
        body (AppendTransactionNoteBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, AppendTransactionNoteResponse200]
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    id: int,
    *,
    client: Union[AuthenticatedClient, Client],
    body: AppendTransactionNoteBody,
    idempotency_key: str,
) -> Response[Union[Any, AppendTransactionNoteResponse200]]:
    """Append a note to a transaction (scope transaction.write).

    Args:
        id (int):
        idempotency_key (str):
        body (AppendTransactionNoteBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, AppendTransactionNoteResponse200]]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: int,
    *,
    client: Union[AuthenticatedClient, Client],
    body: AppendTransactionNoteBody,
    idempotency_key: str,
) -> Optional[Union[Any, AppendTransactionNoteResponse200]]:
    """Append a note to a transaction (scope transaction.write).

    Args:
        id (int):
        idempotency_key (str):
        body (AppendTransactionNoteBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, AppendTransactionNoteResponse200]
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
