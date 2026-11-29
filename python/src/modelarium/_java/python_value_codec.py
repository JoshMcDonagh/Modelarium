import base64
import pickle
from typing import cast, Any


def encode(java_value: object) -> object:
    serialised = pickle.dumps(cast(Any, java_value).payload().value, protocol=pickle.HIGHEST_PROTOCOL)
    from modelarium._java import to_java
    return to_java(base64.b64encode(serialised).decode("ascii"))


def decode(encoded: str) -> object:
    from modelarium._java import to_java
    from modelarium._java import to_python
    return to_java(pickle.loads(base64.b64decode(to_python(str, encoded), validate=True)))
