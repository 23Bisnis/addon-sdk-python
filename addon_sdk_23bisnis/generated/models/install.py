from typing import Any, Dict, List, Type, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Install")


@_attrs_define
class Install:
    """
    Attributes:
        install_id (int):
        tenant_id (int):
        addon_version_id (int):
        granted_scopes (List[str]):
        api_version (str):
    """

    install_id: int
    tenant_id: int
    addon_version_id: int
    granted_scopes: List[str]
    api_version: str
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        install_id = self.install_id

        tenant_id = self.tenant_id

        addon_version_id = self.addon_version_id

        granted_scopes = self.granted_scopes

        api_version = self.api_version

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "install_id": install_id,
                "tenant_id": tenant_id,
                "addon_version_id": addon_version_id,
                "granted_scopes": granted_scopes,
                "api_version": api_version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        install_id = d.pop("install_id")

        tenant_id = d.pop("tenant_id")

        addon_version_id = d.pop("addon_version_id")

        granted_scopes = cast(List[str], d.pop("granted_scopes"))

        api_version = d.pop("api_version")

        install = cls(
            install_id=install_id,
            tenant_id=tenant_id,
            addon_version_id=addon_version_id,
            granted_scopes=granted_scopes,
            api_version=api_version,
        )

        install.additional_properties = d
        return install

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
