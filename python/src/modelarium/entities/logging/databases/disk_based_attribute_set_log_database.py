from modelarium.entities.logging.databases.java_attribute_set_log_database import JavaAttributeSetLogDatabase


class DiskBasedAttributeSetLogDatabase(JavaAttributeSetLogDatabase):
    def __init__(self) -> None:
        from modelarium._java import create_python_value_codec
        self._codec = create_python_value_codec()

        from modelarium._java import java_class
        super().__init__(
            java_class("modelarium.entities.logging.databases.DiskBasedAttributeSetLogDatabase")(self._codec)
        )
