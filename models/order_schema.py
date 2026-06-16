from pydantic import (
    BaseModel,
    Field,
    field_validator
)

from typing import Literal

from services.memory_service import MENU


class PizzaItem(BaseModel):

    pizza_name: str

    size: Literal[
        "Small",
        "Medium",
        "Large"
    ] | None = None

    quantity: int | None = Field(
        default=None,
        gt=0
    )

    @field_validator("pizza_name")
    @classmethod
    def validate_pizza(cls, value):

        if value not in MENU:
            raise ValueError(
                f"Pizza must be one of {list(MENU.keys())}"
            )

        return value


class OrderAction(BaseModel):

    action: Literal[
        "add_order",
        "update_order",
        "remove_order",
        "view_order",
        "checkout",
        "show_history",
        "new_order",
        "menu"
    ] | None = None

    items: list[PizzaItem] = []

    order_id: int | None = None