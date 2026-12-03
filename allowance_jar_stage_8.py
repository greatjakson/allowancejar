# === Stage 8: Генерация идентификаторов ===
# Project: AllowanceJar
import string
import secrets

PROJECT_PREFIX = "allowancejar"


def _is_valid_token_chars(token: str) -> bool:
    return all(c in string.ascii_letters + string.digits + "-" for c in token)


def _is_reserved(token: str) -> bool:
    return token in ("id", "token", "allowancejar", "allowance", "jar")


def _generate_random_token() -> str:
    alphabet = string.ascii_letters + string.digits
    return "".join(secrets.choice(alphabet) for _ in range(12))


def _generate_uniquely_prefixed_id(existing: set[str]) -> str:
    while True:
        candidate = f"{PROJECT_PREFIX}-{secrets.token_hex(4)}"
        if candidate not in existing and _is_valid_token_chars(candidate) and not _is_reserved(candidate):
            return candidate


def check_unique_id(existing: set[str], count: int = 1) -> list[str]:
    ids = []
    for _ in range(count):
        ids.append(_generate_uniquely_prefixed_id(existing))
        existing.add(ids[-1])
    return ids


if __name__ == "__main__":
    ids = check_unique_id(existing=set(), count=3)
    for id_value in ids:
        print(id_value)
