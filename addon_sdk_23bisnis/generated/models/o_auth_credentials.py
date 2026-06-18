from typing import Any, Dict, List, Type, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="OAuthCredentials")


@_attrs_define
class OAuthCredentials:
    """
    Attributes:
        install_id (int):
        tenant_id (int):
        signing_secret (str): Per-install HMAC secret for verifying webhooks/dispatch/proxy and signing callbacks.
        platform_oauth_token (str): Bearer token for Platform API calls.
        scopes_granted (List[str]):
    """

    install_id: int
    tenant_id: int
    signing_secret: str
    platform_oauth_token: str
    scopes_granted: List[str]
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        install_id = self.install_id

        tenant_id = self.tenant_id

        signing_secret = self.signing_secret

        platform_oauth_token = self.platform_oauth_token

        scopes_granted = self.scopes_granted

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "install_id": install_id,
                "tenant_id": tenant_id,
                "signing_secret": signing_secret,
                "platform_oauth_token": platform_oauth_token,
                "scopes_granted": scopes_granted,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        install_id = d.pop("install_id")

        tenant_id = d.pop("tenant_id")

        signing_secret = d.pop("signing_secret")

        platform_oauth_token = d.pop("platform_oauth_token")

        scopes_granted = cast(List[str], d.pop("scopes_granted"))

        o_auth_credentials = cls(
            install_id=install_id,
            tenant_id=tenant_id,
            signing_secret=signing_secret,
            platform_oauth_token=platform_oauth_token,
            scopes_granted=scopes_granted,
        )

        o_auth_credentials.additional_properties = d
        return o_auth_credentials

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
