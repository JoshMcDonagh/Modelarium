from modelarium._java.objects.protected_constructor_wrapper_object import ProtectedConstructorWrapperObject


class ReadOnlyClock(ProtectedConstructorWrapperObject):
    @property
    def current_tick(self) -> int:
        from modelarium._java import to_python
        return to_python(int, self._java_object.currentTick())

    @property
    def total_tick_count(self) -> int:
        from modelarium._java import to_python
        return to_python(int, self._java_object.totalTickCount())

    @property
    def is_finished(self) -> bool:
        from modelarium._java import to_python
        return to_python(bool, self._java_object.isFinished())
