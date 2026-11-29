from __future__ import annotations

from abc import abstractmethod
from typing import TYPE_CHECKING

from modelarium._java.objects.protected_constructor_wrapper_object import ProtectedConstructorWrapperObject

if TYPE_CHECKING:
    from modelarium.entities.attributes.sets.read_only.read_only_attribute_set import ReadOnlyAttributeSet
    from modelarium.entities.logging.entity_log import EntityLog
    from modelarium.entities.attributes.events.read_only_event import ReadOnlyEvent
    from modelarium.entities.attributes.properties.read_only_property import ReadOnlyProperty
    from modelarium.entities.attributes.routines.read_only_routine import ReadOnlyRoutine


class ReadOnlyEntity(ProtectedConstructorWrapperObject):
    def name(self) -> str:
        from modelarium._java import to_python
        return to_python(str, self._java_object.name())

    def attribute_set_count(self) -> int:
        from modelarium._java import to_python
        return to_python(int, self._java_object.attributeSetCount())

    def attribute_count(self) -> int:
        from modelarium._java import to_python
        return to_python(int, self._java_object.attributeCount())

    @abstractmethod
    def get_attribute_set(self, attribute_set_identifier: int | str) -> ReadOnlyAttributeSet:
        pass

    def get_log(self) -> EntityLog:
        from modelarium.entities.logging.entity_log import EntityLog
        from modelarium._java import to_python
        return to_python(EntityLog, self._java_object.getLog())

    def get_event(self, attribute_set_name: str, event_name: str) -> ReadOnlyEvent:
        from modelarium.entities.attributes.events.read_only_event import ReadOnlyEvent
        from modelarium._java import to_python
        from modelarium._java import to_java
        return to_python(ReadOnlyEvent, self._java_object.getEvent(to_java(attribute_set_name), to_java(event_name)))

    def get_routine(self, attribute_set_name: str, routine_name: str) -> ReadOnlyRoutine:
        from modelarium.entities.attributes.routines.read_only_routine import ReadOnlyRoutine
        from modelarium._java import to_python
        from modelarium._java import to_java
        return to_python(
            ReadOnlyRoutine,
            self._java_object.getRoutine(to_java(attribute_set_name), to_java(routine_name))
        )

    def get_property(self, attribute_set_name: str, property_name: str) -> ReadOnlyProperty:
        from modelarium.entities.attributes.properties.read_only_property import ReadOnlyProperty
        from modelarium._java import to_python
        from modelarium._java import to_java
        return to_python(
            ReadOnlyProperty,
            self._java_object.getProperty(to_java(attribute_set_name), to_java(property_name))
        )
