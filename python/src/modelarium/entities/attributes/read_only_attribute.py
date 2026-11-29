from __future__ import annotations

from typing import TYPE_CHECKING

from modelarium._java.objects.protected_constructor_wrapper_object import ProtectedConstructorWrapperObject

if TYPE_CHECKING:
    from modelarium.entities.attributes.attribute_access_level import AttributeAccessLevel


class ReadOnlyAttribute(ProtectedConstructorWrapperObject):
    @property
    def name(self) -> str:
        from modelarium._java import to_python
        return to_python(str, self._java_object.name())

    @property
    def is_logged(self) -> bool:
        from modelarium._java import to_python
        return to_python(bool, self._java_object.isLogged())

    @property
    def access_level(self) -> AttributeAccessLevel:
        from modelarium.entities.attributes.attribute_access_level import AttributeAccessLevel
        from modelarium._java import to_python
        return to_python(AttributeAccessLevel, self._java_object.accessLevel())
