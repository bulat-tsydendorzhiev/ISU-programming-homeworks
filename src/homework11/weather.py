import os
import requests
from dotenv import load_dotenv


load_dotenv()


def fetch_weather_data(city_name: str, api_key: str) -> dict:
    """Выполняет сетевой запрос к API OpenWeatherMap."""
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q": city_name, "appid": api_key, "units": "metric", "lang": "ru"}

    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()


def format_weather_report(data: dict) -> str:
    """Форматирует сырые данные от API в читаемый текстовый отчет."""
    city = data["name"]
    country = data["sys"]["country"]
    weather_desc = data["weather"][0]["description"]
    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]

    return (
        f"\nПогода в {city}, {country}:\n"
        f"  Состояние: {weather_desc.capitalize()}\n"
        f"  Температура: {temp}°C (ощущается как {feels_like}°C)\n"
        f"  Влажность: {humidity}%"
    )


def handle_weather_error(err: Exception) -> str:
    """Определяет понятный текст ошибки для пользователя."""
    if isinstance(err, requests.exceptions.HTTPError) and err.response is not None:
        status_code = err.response.status_code
        if status_code == 404:
            return "\nОшибка: Город не найден. Проверьте правильность написания."
        if status_code == 401:
            return "\nОшибка: Неверный API-ключ."
        return f"\nОшибка HTTP: {err}"
    return f"\nПроизошла ошибка: {err}"


def get_weather(city_name: str, api_key: str) -> None:
    """Связующая функция (контроллер) для вывода в консоль."""
    try:
        data = fetch_weather_data(city_name, api_key)
        report = format_weather_report(data)
        print(report)
    except Exception as err:
        error_msg = handle_weather_error(err)
        print(error_msg)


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

        get_weather(user_city, api_key)
        print("------------------------")


if __name__ == "__main__":
    main()
