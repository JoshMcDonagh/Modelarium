from __future__ import annotations

from typing import override, TYPE_CHECKING

from modelarium.entities.attributes.environment_attribute import EnvironmentAttribute
from modelarium.entities.attributes.events.event import Event

if TYPE_CHECKING:
    from modelarium.entities.attributes.attribute_access_level import AttributeAccessLevel


class EnvironmentEvent(Event, EnvironmentAttribute):
    def __init__(self, name: str, is_logged: bool, access_level: AttributeAccessLevel) -> None:
        super().__init__(
            name,
            is_logged,
            access_level,
            "modelarium.entities.attributes.events.functional.FunctionalEnvironmentEvent",
            "modelarium.entities.attributes.events.functional.EnvironmentEventRunFunction",
            "modelarium.entities.attributes.events.functional.EnvironmentEventIsTriggeredFunction"
        )

    @override
    def _java_is_triggered(self, java_context: object) -> object:
        from modelarium._java import to_python
        from modelarium.entities.contexts.environment_context import EnvironmentContext
        from modelarium._java import to_java
        return to_java(self._is_triggered(to_python(EnvironmentContext, java_context)))

    @override
    def _java_run(self, java_context: object) -> None:
        from modelarium._java import to_python
        from modelarium.entities.contexts.environment_context import EnvironmentContext
        self._run(to_python(EnvironmentContext, java_context))
