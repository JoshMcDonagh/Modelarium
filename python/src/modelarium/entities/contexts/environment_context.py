from __future__ import annotations

from typing import override, TYPE_CHECKING

from modelarium.entities.contexts.context import Context

if TYPE_CHECKING:
    from modelarium.entities.environment import Environment
    from modelarium.entities.attributes.environment_attribute import EnvironmentAttribute
    from modelarium.entities.attributes.sets.environment_attribute_set import EnvironmentAttributeSet


class EnvironmentContext(Context):
    @override
    def get_this_attribute(self) -> EnvironmentAttribute:
        this_java_attribute = self._java_object.getThisAttribute()

        from modelarium._java import to_python, java_class_name_of
        if (java_class_name_of(this_java_attribute) ==
                "modelarium.entities.attributes.events.functional.FunctionalEnvironmentEvent"):
            from modelarium.entities.attributes.events.environment_event import EnvironmentEvent
            return to_python(EnvironmentEvent, this_java_attribute)

        if (java_class_name_of(this_java_attribute) ==
                "modelarium.python.entities.attributes.properties.functional.PythonFunctionalEnvironmentProperty"):
            from modelarium.entities.attributes.properties.environment_property import EnvironmentProperty
            return to_python(EnvironmentProperty, this_java_attribute)

        if (java_class_name_of(this_java_attribute) ==
                "modelarium.entities.attributes.routines.functional.FunctionalEnvironmentRoutine"):
            from modelarium.entities.attributes.routines.environment_routine import EnvironmentRoutine
            return to_python(EnvironmentRoutine, this_java_attribute)

        raise RuntimeError("Java attribute class type could not be converted to python object")

    @override
    def get_this_entity(self) -> Environment:
        from modelarium.entities.environment import Environment
        from modelarium._java import to_python
        return to_python(Environment, self._java_object.getThisEntity())

    @override
    def get_this_attribute_set(self) -> EnvironmentAttributeSet:
        from modelarium.entities.attributes.sets.environment_attribute_set import EnvironmentAttributeSet
        from modelarium._java import to_python
        return to_python(EnvironmentAttributeSet, self._java_object.getThisAttributeSet())
