from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.iframe_context_context import IframeContextContext


T = TypeVar("T", bound="IframeContext")


@_attrs_define
class IframeContext:
    """
    Attributes:
        tenant_id (int):
        install_id (int):
        user_id (int):
        user_role (str):
        page_id (str):
        context (Union[Unset, IframeContextContext]):
    """

    tenant_id: int
    install_id: int
    user_id: int
    user_role: str
    page_id: str
    context: Union[Unset, "IframeContextContext"] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        tenant_id = self.tenant_id

        install_id = self.install_id

        user_id = self.user_id

        user_role = self.user_role

        page_id = self.page_id

        context: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.context, Unset):
            context = self.context.to_dict()

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tenant_id": tenant_id,
                "install_id": install_id,
                "user_id": user_id,
                "user_role": user_role,
                "page_id": page_id,
            }
        )
        if context is not UNSET:
            field_dict["context"] = context

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.iframe_context_context import IframeContextContext

        d = src_dict.copy()
        tenant_id = d.pop("tenant_id")

        install_id = d.pop("install_id")

        user_id = d.pop("user_id")

        user_role = d.pop("user_role")

        page_id = d.pop("page_id")

        _context = d.pop("context", UNSET)
        context: Union[Unset, IframeContextContext]
        if isinstance(_context, Unset):
            context = UNSET
        else:
            context = IframeContextContext.from_dict(_context)

        iframe_context = cls(
            tenant_id=tenant_id,
            install_id=install_id,
            user_id=user_id,
            user_role=user_role,
            page_id=page_id,
            context=context,
        )

        iframe_context.additional_properties = d
        return iframe_context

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
