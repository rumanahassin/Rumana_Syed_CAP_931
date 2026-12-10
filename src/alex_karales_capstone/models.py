"""Validated data shared by the interface and the workflow."""
from dataclasses import asdict, dataclass
from urllib.parse import urlsplit


def valid_url(value: str) -> bool:
    """Basic syntax check only; NOT safe URL fetching or SSRF protection."""
    try:
        parsed = urlsplit(value)
        _ = parsed.port  # Raises for malformed port values.
        return (
            parsed.scheme in {"http", "https"}
            and bool(parsed.hostname)
            and not parsed.username
            and not parsed.password
            and not any(char.isspace() for char in value)
        )
    except ValueError:
        return False


@dataclass(frozen=True)
class SalesInputs:
    product_name: str
    company_url: str
    product_category: str
    competitors: tuple[str, ...]
    value_proposition: str
    target_customer: str

    @classmethod
    def from_form(cls, product_name, company_url, product_category,
                  competitors, value_proposition, target_customer):
        fields = [product_name, company_url, product_category,
                  value_proposition, target_customer]
        fields = [field.strip() for field in fields]
        if not all(fields):
            raise ValueError("Complete all required fields.")
        if any(len(field) > 2000 for field in fields):
            raise ValueError("Keep each field under 2,001 characters.")
        urls = tuple(dict.fromkeys(
            line.strip() for line in competitors.splitlines() if line.strip()
        ))
        if not valid_url(fields[1]):
            raise ValueError("Enter a valid HTTP(S) company URL.")
        if not urls or len(urls) > 10 or not all(valid_url(u) and len(u) <= 2000 for u in urls):
            raise ValueError("Enter 1–10 valid competitor URLs, one per line.")
        return cls(fields[0], fields[1], fields[2], urls, fields[3], fields[4])

    def to_dict(self):
        return asdict(self)


def example_inputs() -> SalesInputs:
    return SalesInputs.from_form(
        "Intelligent Analytics Platform", "https://example.com",
        "Enterprise Data Analytics", "https://example.org",
        "Automate reporting and improve business intelligence.",
        "Chief Data Officer (example role)",
    )
