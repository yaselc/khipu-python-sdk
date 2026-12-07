from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReceiverPostReceiverRotateSecret2")


@_attrs_define
class ReceiverPostReceiverRotateSecret2:
    """Objeto para respuesta de rotación del secreto de una cuenta de cobro.

    Attributes:
        receiver_id (int): Identificador único de la cuenta de cobro hija. Example: 934568.
        secret (str): Nuevo secreto de la cuenta de cobro hija. Úsalo para firmar las llamadas a la API que hagas en
            nombre de esa cuenta, por ejemplo para crear cobros. Example: b2025dc47a29a04592fa3c1191110370db0e208c.
        secret_expires_date (datetime.datetime | None | Unset): Fecha (ISO-8601) en que el secreto anterior deja de
            funcionar. Es `null` si `grace_period_hours` fue 0. Example: 2026-11-18T15:30:00Z.
    """

    receiver_id: int
    secret: str
    secret_expires_date: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        receiver_id = self.receiver_id

        secret = self.secret

        secret_expires_date: None | str | Unset
        if isinstance(self.secret_expires_date, Unset):
            secret_expires_date = UNSET
        elif isinstance(self.secret_expires_date, datetime.datetime):
            secret_expires_date = self.secret_expires_date.isoformat()
        else:
            secret_expires_date = self.secret_expires_date

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "receiver_id": receiver_id,
                "secret": secret,
            }
        )
        if secret_expires_date is not UNSET:
            field_dict["secret_expires_date"] = secret_expires_date

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        receiver_id = d.pop("receiver_id")

        secret = d.pop("secret")

        def _parse_secret_expires_date(
            data: object,
        ) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                secret_expires_date_type_0 = isoparse(data)

                return secret_expires_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        secret_expires_date = _parse_secret_expires_date(
            d.pop("secret_expires_date", UNSET)
        )

        receiver_post_receiver_rotate_secret_2 = cls(
            receiver_id=receiver_id,
            secret=secret,
            secret_expires_date=secret_expires_date,
        )

        receiver_post_receiver_rotate_secret_2.additional_properties = d
        return receiver_post_receiver_rotate_secret_2

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
