from __future__ import annotations

from typing import TYPE_CHECKING

from modelarium._java.objects.protected_constructor_wrapper_object import ProtectedConstructorWrapperObject

if TYPE_CHECKING:
    from modelarium.entities.logging.attribute_set_log import AttributeSetLog


class EntityLog(ProtectedConstructorWrapperObject):
    def get_entity_name(self) -> str:
        from modelarium._java import to_python
        return to_python(str, self._java_object.getEntityName())

    def get(self, attribute_set_id: int | str) -> AttributeSetLog:
        from modelarium.entities.logging.attribute_set_log import AttributeSetLog
        from modelarium._java import to_python
        from modelarium._java import to_java
        return to_python(AttributeSetLog, self._java_object.get(to_java(attribute_set_id)))

    @property
    def attribute_set_log_count(self) -> int:
        from modelarium._java import to_python
        return to_python(int, self._java_object.attributeSetLogCount())

    def disconnect_databases(self) -> None:
        self._java_object.disconnectDatabases()
