from __future__ import annotations

from typing import override, TYPE_CHECKING

from modelarium.entities.attributes.sets.read_only.read_only_attribute_set import ReadOnlyAttributeSet

if TYPE_CHECKING:
    from modelarium.entities.attributes.events.read_only_event import ReadOnlyEvent
    from modelarium.entities.attributes.properties.read_only_property import ReadOnlyProperty
    from modelarium.entities.attributes.read_only_attribute import ReadOnlyAttribute
    from modelarium.entities.attributes.routines.read_only_routine import ReadOnlyRoutine


class ReadOnlyEnvironmentAttributeSet(ReadOnlyAttributeSet):
    @override
    def get(self, attribute_id: int | str) -> ReadOnlyAttribute:
        from modelarium._java import to_python
        from modelarium.entities.attributes.read_only_attribute import ReadOnlyAttribute
        from modelarium._java import to_java
        return to_python(ReadOnlyAttribute, self._java_object.get(to_java(attribute_id)))

    @override
    def get_event(self, event_id: int | str) -> ReadOnlyEvent:
        from modelarium._java import to_python
        from modelarium.entities.attributes.events.read_only_event import ReadOnlyEvent
        from modelarium._java import to_java
        return to_python(ReadOnlyEvent, self._java_object.getEvent(to_java(event_id)))

    @override
    def get_routine(self, routine_id: int | str) -> ReadOnlyRoutine:
        from modelarium._java import to_python
        from modelarium.entities.attributes.routines.read_only_routine import ReadOnlyRoutine
        from modelarium._java import to_java
        return to_python(ReadOnlyRoutine, self._java_object.getRoutine(to_java(routine_id)))

    @override
    def get_property(self, property_id: int | str) -> ReadOnlyProperty:
        from modelarium._java import to_python
        from modelarium.entities.attributes.properties.read_only_property import ReadOnlyProperty
        from modelarium._java import to_java
        return to_python(ReadOnlyProperty, self._java_object.getProperty(to_java(property_id)))
