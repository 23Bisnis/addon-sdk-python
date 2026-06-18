from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProxyIdentity")


@_attrs_define
class ProxyIdentity:
    """
    Attributes:
        tenant_id (int):
        install_id (int):
        reseller_id (Union[Unset, int]):
        user_id (Union[Unset, int]):
    """

    tenant_id: int
    install_id: int
    reseller_id: Union[Unset, int] = UNSET
    user_id: Union[Unset, int] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        tenant_id = self.tenant_id

        install_id = self.install_id

        reseller_id = self.reseller_id

        user_id = self.user_id

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tenant_id": tenant_id,
                "install_id": install_id,
            }
        )
        if reseller_id is not UNSET:
            field_dict["reseller_id"] = reseller_id
        if user_id is not UNSET:
            field_dict["user_id"] = user_id

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        tenant_id = d.pop("tenant_id")

        install_id = d.pop("install_id")

        reseller_id = d.pop("reseller_id", UNSET)

        user_id = d.pop("user_id", UNSET)

        proxy_identity = cls(
            tenant_id=tenant_id,
            install_id=install_id,
            reseller_id=reseller_id,
            user_id=user_id,
        )

        proxy_identity.additional_properties = d
        return proxy_identity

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
