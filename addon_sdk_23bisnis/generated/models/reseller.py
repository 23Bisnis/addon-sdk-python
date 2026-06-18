import datetime
from typing import Any, Dict, List, Type, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="Reseller")


@_attrs_define
class Reseller:
    """
    Attributes:
        id (int):
        company_id (int):
        nama (str):
        group_id (int):
        cluster_id (int):
        kind (str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        upline_id (Union[None, Unset, int]):
    """

    id: int
    company_id: int
    nama: str
    group_id: int
    cluster_id: int
    kind: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    upline_id: Union[None, Unset, int] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        id = self.id

        company_id = self.company_id

        nama = self.nama

        group_id = self.group_id

        cluster_id = self.cluster_id

        kind = self.kind

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        upline_id: Union[None, Unset, int]
        if isinstance(self.upline_id, Unset):
            upline_id = UNSET
        else:
            upline_id = self.upline_id

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "company_id": company_id,
                "nama": nama,
                "group_id": group_id,
                "cluster_id": cluster_id,
                "kind": kind,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if upline_id is not UNSET:
            field_dict["upline_id"] = upline_id

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        id = d.pop("id")

        company_id = d.pop("company_id")

        nama = d.pop("nama")

        group_id = d.pop("group_id")

        cluster_id = d.pop("cluster_id")

        kind = d.pop("kind")

        created_at = isoparse(d.pop("created_at"))

        updated_at = isoparse(d.pop("updated_at"))

        def _parse_upline_id(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        upline_id = _parse_upline_id(d.pop("upline_id", UNSET))

        reseller = cls(
            id=id,
            company_id=company_id,
            nama=nama,
            group_id=group_id,
            cluster_id=cluster_id,
            kind=kind,
            created_at=created_at,
            updated_at=updated_at,
            upline_id=upline_id,
        )

        reseller.additional_properties = d
        return reseller

    @property
    def additional_keys(self) -> List[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
