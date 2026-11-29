from modelarium.entities.attributes.read_only_attribute import ReadOnlyAttribute


class ReadOnlyEvent(ReadOnlyAttribute):
    def is_triggered(self) -> bool:
        return self._java_object.isTriggered()
