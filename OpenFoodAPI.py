from dataclasses import dataclass
from typing import Any, Iterable, List, Optional


@dataclass(frozen=True)
class ProteinBarOffer:
    name: str
    store: str
    price: float


class OpenFoodAPI:
    """Protein bar comparison helper for non-Kroger stores."""

    ALLOWED_STORES = ("aldi", "walmart", "food lion")

    def __init__(self, *kroger_args: Any, **kroger_kwargs: Any) -> None:
        # Accept the same construction inputs as the Kroger class for compatibility.
        self.kroger_args = kroger_args
        self.kroger_kwargs = kroger_kwargs

    @classmethod
    def _normalize_store(cls, store: str) -> str:
        return " ".join(store.strip().lower().split())

    @classmethod
    def _is_allowed_store(cls, store: str) -> bool:
        return cls._normalize_store(store) in cls.ALLOWED_STORES

    def compare_protein_bar_offers(
        self, offerings: Iterable[dict[str, Any]]
    ) -> List[ProteinBarOffer]:
        """Return protein bar offers from Aldi, Walmart, and Food Lion sorted by price."""
        filtered: List[ProteinBarOffer] = []

        for offering in offerings:
            store = str(offering.get("store", ""))
            if not self._is_allowed_store(store):
                continue

            name = str(offering.get("name", "")).strip()
            if not name:
                continue

            price_value: Optional[Any] = offering.get("price")
            if price_value is None:
                continue

            try:
                price = float(price_value)
            except (TypeError, ValueError):
                continue

            filtered.append(
                ProteinBarOffer(
                    name=name,
                    store=self._normalize_store(store),
                    price=price,
                )
            )

        return sorted(filtered, key=lambda offer: offer.price)
