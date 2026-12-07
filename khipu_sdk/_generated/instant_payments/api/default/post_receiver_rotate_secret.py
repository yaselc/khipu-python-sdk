from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.receiver_post_receiver_rotate_secret import (
    ReceiverPostReceiverRotateSecret,
)
from ...models.receiver_post_receiver_rotate_secret_2 import (
    ReceiverPostReceiverRotateSecret2,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: str,
    *,
    body: ReceiverPostReceiverRotateSecret | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v3/receivers/{id}/rotateSecret".format(
            id=quote(str(id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ReceiverPostReceiverRotateSecret2 | None:
    if response.status_code == 200:
        response_200 = ReceiverPostReceiverRotateSecret2.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | ReceiverPostReceiverRotateSecret2]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReceiverPostReceiverRotateSecret | Unset = UNSET,
) -> Response[Any | ReceiverPostReceiverRotateSecret2]:
    """Rotate receiver secret

     **Esta función sólo está disponible para los comercios de tipo integrador.**
    Genera un nuevo secreto para una cuenta de cobro hija y lo devuelve en la respuesta. La cuenta de
    cobro hija usa ese secreto para firmar sus llamadas a la API, por ejemplo para crear cobros. Solo el
    integrador padre puede rotar el secreto de sus cuentas de cobro hijas, y se autentica con su propia
    API key.
    Con `grace_period_hours` se elige cuántas horas sigue funcionando el secreto anterior. Así el
    integrador alcanza a cambiar al nuevo secreto sin que las llamadas de la cuenta de cobro hija
    fallen. Con 0, el secreto anterior deja de funcionar de inmediato.

    Args:
        id (str):
        body (ReceiverPostReceiverRotateSecret | Unset): Objeto para rotar el secreto de una
            cuenta de cobro hija.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ReceiverPostReceiverRotateSecret2]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReceiverPostReceiverRotateSecret | Unset = UNSET,
) -> Any | ReceiverPostReceiverRotateSecret2 | None:
    """Rotate receiver secret

     **Esta función sólo está disponible para los comercios de tipo integrador.**
    Genera un nuevo secreto para una cuenta de cobro hija y lo devuelve en la respuesta. La cuenta de
    cobro hija usa ese secreto para firmar sus llamadas a la API, por ejemplo para crear cobros. Solo el
    integrador padre puede rotar el secreto de sus cuentas de cobro hijas, y se autentica con su propia
    API key.
    Con `grace_period_hours` se elige cuántas horas sigue funcionando el secreto anterior. Así el
    integrador alcanza a cambiar al nuevo secreto sin que las llamadas de la cuenta de cobro hija
    fallen. Con 0, el secreto anterior deja de funcionar de inmediato.

    Args:
        id (str):
        body (ReceiverPostReceiverRotateSecret | Unset): Objeto para rotar el secreto de una
            cuenta de cobro hija.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ReceiverPostReceiverRotateSecret2
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReceiverPostReceiverRotateSecret | Unset = UNSET,
) -> Response[Any | ReceiverPostReceiverRotateSecret2]:
    """Rotate receiver secret

     **Esta función sólo está disponible para los comercios de tipo integrador.**
    Genera un nuevo secreto para una cuenta de cobro hija y lo devuelve en la respuesta. La cuenta de
    cobro hija usa ese secreto para firmar sus llamadas a la API, por ejemplo para crear cobros. Solo el
    integrador padre puede rotar el secreto de sus cuentas de cobro hijas, y se autentica con su propia
    API key.
    Con `grace_period_hours` se elige cuántas horas sigue funcionando el secreto anterior. Así el
    integrador alcanza a cambiar al nuevo secreto sin que las llamadas de la cuenta de cobro hija
    fallen. Con 0, el secreto anterior deja de funcionar de inmediato.

    Args:
        id (str):
        body (ReceiverPostReceiverRotateSecret | Unset): Objeto para rotar el secreto de una
            cuenta de cobro hija.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ReceiverPostReceiverRotateSecret2]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReceiverPostReceiverRotateSecret | Unset = UNSET,
) -> Any | ReceiverPostReceiverRotateSecret2 | None:
    """Rotate receiver secret

     **Esta función sólo está disponible para los comercios de tipo integrador.**
    Genera un nuevo secreto para una cuenta de cobro hija y lo devuelve en la respuesta. La cuenta de
    cobro hija usa ese secreto para firmar sus llamadas a la API, por ejemplo para crear cobros. Solo el
    integrador padre puede rotar el secreto de sus cuentas de cobro hijas, y se autentica con su propia
    API key.
    Con `grace_period_hours` se elige cuántas horas sigue funcionando el secreto anterior. Así el
    integrador alcanza a cambiar al nuevo secreto sin que las llamadas de la cuenta de cobro hija
    fallen. Con 0, el secreto anterior deja de funcionar de inmediato.

    Args:
        id (str):
        body (ReceiverPostReceiverRotateSecret | Unset): Objeto para rotar el secreto de una
            cuenta de cobro hija.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ReceiverPostReceiverRotateSecret2
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
