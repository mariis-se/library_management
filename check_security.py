from app.security.security import (
    hash_password,
    verify_password,
    create_access_token,
    decode_access_token
)


print("\n1. ХЕШИРОВАНИЕ ПАРОЛЯ")

password = "SchoolPass123"

hashed = hash_password(password)

print("Исходный тестовый пароль:", password)
print("Хеш:", hashed)


print("\n2. ПРОВЕРКА ПАРОЛЯ")

correct = verify_password(
    "SchoolPass123",
    hashed
)

incorrect = verify_password(
    "WrongPassword",
    hashed
)

print("Правильный пароль:", correct)
print("Неправильный пароль:", incorrect)

assert correct is True
assert incorrect is False


print("\n3. СОЗДАНИЕ ТОКЕНА")

token = create_access_token({
    "sub": "1"
})

print("JWT:", token)


print("\n4. ПРОВЕРКА ТОКЕНА")

payload = decode_access_token(token)

print("Данные токена:", payload)

assert payload is not None
assert payload["sub"] == "1"


print("\n5. ПРОВЕРКА НЕКОРРЕКТНОГО ТОКЕНА")

invalid = decode_access_token("invalid_token")

print("Результат:", invalid)

assert invalid is None


print("\nВсе проверки безопасности прошли успешно!")