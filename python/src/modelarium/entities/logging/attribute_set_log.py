from modelarium._java.objects.protected_constructor_wrapper_object import ProtectedConstructorWrapperObject


class AttributeSetLog(ProtectedConstructorWrapperObject):
    def get_owner_name(self) -> str:
        from modelarium._java import to_python
        return to_python(str, self._java_object.getOwnerName())

    def get_attribute_set_name(self) -> str:
        from modelarium._java import to_python
        return to_python(str, self._java_object.getAttributeSetName())

    def get_attribute_names_list(self) -> list[str]:
        from modelarium._java import to_python
        return to_python(list[str], self._java_object.getAttributeNamesList())

    @property
    def attribute_log_count(self) -> int:
        from modelarium._java import to_python
        return to_python(int, self._java_object.attributeLogCount())

    @property
    def attribute_log_entry_count(self) -> int:
        from modelarium._java import to_python
        return to_python(int, self._java_object.attributeLogEntryCount())

    def get_values(self, attribute_name: str) -> list[object]:
        from modelarium._java import to_python
        from modelarium._java import to_java
        return to_python(list[object], self._java_object.getValues(to_java(attribute_name)))

    def disconnect_database(self) -> None:
        self._java_object.disconnectDatabase()
