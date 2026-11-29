from modelarium.entities.attributes.read_only_attribute import ReadOnlyAttribute


class ReadOnlyEvent(ReadOnlyAttribute):
    def is_triggered(self) -> bool:
        from modelarium._java import to_python
        return to_python(bool, self._java_object.isTriggered())
