from pydantic import BaseModel, model_validator, ConfigDict


class TypeParameter(BaseModel):
    """Class A_B"""

    model_config = ConfigDict(extra="allow")

    @model_validator(mode="before")
    @classmethod
    def handle_field(cls, data: dict[str, str]) -> dict[str, str]:
        """Handle field."""
        type_list: list[str] = ["string", "number"]
        try:
            for _, value in data.items():
                if value not in type_list:
                    raise TypeError("error type: type need to be"
                                    "string or number")
                return data
        except TypeError as e:
            print(f"type error: {e}")
