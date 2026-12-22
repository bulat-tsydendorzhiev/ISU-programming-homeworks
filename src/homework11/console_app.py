import os
from dotenv import load_dotenv
from homework11.weather_service import get_weather


load_dotenv()


def main() -> None:
    api_key = os.getenv("OPENWEATHER_API_KEY")

    if not api_key:
        print("\nОшибка: API ключ не найден в файле .env или переменных окружения.")
        print("Создайте файл .env и добавьте строку: OPENWEATHER_API_KEY=ваш_ключ")
        return

    print("--- Консольный клиент погоды ---")
    print("Чтобы выйти, наберите `exit`.")
    print("------------------------")
    while True:
        user_city = input("Введите название населенного пункта: ").strip()

        if user_city == "exit":
            return

        if not user_city:
            print("Название города не может быть пустым.")
            return

        report = get_weather(user_city, api_key)
        print(report)
        print("------------------------")


if __name__ == "__main__":
    main()