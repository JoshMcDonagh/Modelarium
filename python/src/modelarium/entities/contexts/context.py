from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Callable, TYPE_CHECKING

import jpype

from modelarium._java.objects.protected_constructor_wrapper_object import ProtectedConstructorWrapperObject

if TYPE_CHECKING:
    from modelarium.entities.agent import Agent
    from modelarium.entities.agent_sets.agent_set import AgentSet
    from modelarium.entities.agent_sets.read_only_agent_set import ReadOnlyAgentSet
    from modelarium.entities.attributes.attribute import Attribute
    from modelarium.entities.attributes.sets.attribute_set import AttributeSet
    from modelarium.entities.entity import Entity
    from modelarium.entities.read_only.read_only_agent import ReadOnlyAgent
    from modelarium.read_only_clock import ReadOnlyClock
    from modelarium.utils.random_generator import RandomGenerator


class Context(ABC, ProtectedConstructorWrapperObject):
    def get_clock(self) -> ReadOnlyClock:
        from modelarium.read_only_clock import ReadOnlyClock
        from modelarium._java import to_python
        return to_python(ReadOnlyClock, self._java_object.getClock())

    def does_agent_exist_in_this_core(self, agent_name: str) -> bool:
        from modelarium._java import to_python
        from modelarium._java import to_java
        return to_python(bool, self._java_object.doesAgentExistInThisCore(to_java(agent_name)))

    def get_current_population_size(self) -> int:
        from modelarium._java import to_python
        return to_python(bool, self._java_object.getCurrentPopulationSize())

    def get_agent(self, target_agent_name: str) -> ReadOnlyAgent:
        from modelarium.entities.read_only.read_only_agent import ReadOnlyAgent
        from modelarium._java import to_python
        from modelarium._java import to_java
        return to_python(ReadOnlyAgent, self._java_object.getAgent(to_java(target_agent_name)))

    def get_filtered_agents(
            self, agent_filter: Callable[[ReadOnlyAgent], bool],
            include_dead_agents: bool = False
    ) -> ReadOnlyAgentSet:
        from modelarium.entities.agent_sets.read_only_agent_set import ReadOnlyAgentSet
        from modelarium.entities.read_only.read_only_agent import ReadOnlyAgent
        from modelarium._java import to_java
        from modelarium._java import to_python

        java_filter = jpype.JProxy(
            "java.util.function.Predicate",
            dict={"test": lambda java_agent: to_java(agent_filter(to_python(ReadOnlyAgent, java_agent)))}
        )

        return to_python(
            ReadOnlyAgentSet,
            self._java_object.getFilteredAgents(java_filter, to_java(include_dead_agents))
        )

    def get_random(self) -> RandomGenerator:
        from modelarium.utils.random_generator import RandomGenerator
        from modelarium._java import to_python
        return to_python(RandomGenerator, self._java_object.getRandom())

    def add_agent(self, agent: Agent) -> None:
        from modelarium._java import to_java
        return self._java_object.addAgent(to_java(agent))

    def add_agents(self, agents: AgentSet | list[Agent]) -> None:
        from modelarium._java import to_java
        self._java_object.addAgents(to_java(agents))

    def kill_agent(self, agent: str | ReadOnlyAgent) -> None:
        from modelarium.entities.read_only.read_only_agent import ReadOnlyAgent
        if isinstance(agent, ReadOnlyAgent) or isinstance(agent, str):
            from modelarium._java import to_java
            self._java_object.killAgent(to_java(agent))
        else:
            raise TypeError("Agent identifier must be a string or a ReadOnlyAgent, not: {}".format(type(agent)))

    def kill_agents(self, agents: list[str] | ReadOnlyAgentSet) -> None:
        from modelarium._java import to_java
        self._java_object.killAgents(to_java(agents))

    @abstractmethod
    def get_this_attribute(self) -> Attribute:
        pass

    @abstractmethod
    def get_this_entity(self) -> Entity:
        pass

    @abstractmethod
    def get_this_attribute_set(self) -> AttributeSet:
        pass
