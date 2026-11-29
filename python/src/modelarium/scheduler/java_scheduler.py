from __future__ import annotations

from typing import override, TYPE_CHECKING

from modelarium.scheduler.scheduler import Scheduler

if TYPE_CHECKING:
    from modelarium.read_only_clock import ReadOnlyClock
    from modelarium.entities.read_only.read_only_environment import ReadOnlyEnvironment
    from modelarium.entities.agent_sets.agent_set import AgentSet
    from modelarium.utils.random_generator import RandomGenerator


class JavaScheduler(Scheduler):
    def __init__(self, java_obj: object):
        from modelarium._java.objects.wrapper_object import WrapperObject
        WrapperObject.__init__(self, java_obj)

    @override
    def run_tick(
            self,
            thread_name: str,
            clock: ReadOnlyClock,
            environment: ReadOnlyEnvironment,
            agent_set: AgentSet,
            random: RandomGenerator
    ) -> None:
        from modelarium._java import to_java
        self._java_object.runTick(
            to_java(thread_name),
            to_java(clock),
            to_java(environment),
            to_java(agent_set),
            to_java(random)
        )
