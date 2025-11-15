# Alena_difusion_api
# Stable Diffusion API Client

Python клиент для работы с Stable Diffusion WebUI API через автоматическое1111 REST API.

## Описание

Этот пакет предоставляет удобный интерфейс для генерации изображений через Stable Diffusion WebUI API. Класс `StableDiffusionAPI` инкапсулирует все основные операции, включая генерацию изображений, их сохранение и получение информации о системе.

## Требования

- Python 3.7+
- requests
- Запущенный Stable Diffusion WebUI с включенным API (`--api` флаг)

## Установка

1. Убедитесь, что у вас установлен Python 3.7 или выше
2. Установите необходимые зависимости:
```bash
pip install requests
Запустите Stable Diffusion WebUI с API:

bash
python launch.py --api
Использование
Базовый пример
python
from sd_api_client import StableDiffusionAPI

# Инициализация клиента
sd_api = StableDiffusionAPI("http://127.0.0.1:7860")

# Генерация и сохранение изображения
success = sd_api.generate_and_save(
    prompt="cute puppy playing in the garden",
    output_path="puppy.png",
    width=512,
    height=512,
    steps=25
)
Расширенное использование
python
# Генерация с дополнительными параметрами
result = sd_api.generate_image(
    prompt="beautiful landscape with mountains",
    negative_prompt="blurry, low quality",
    width=768,
    height=512,
    steps=30,
    sampler_name="Euler a",
    seed=42,  # Фиксированное зерно
    cfg_scale=7.5
)

if result:
    sd_api.save_image(result['images'][0], "landscape.png")
Получение системной информации
python
# Получить список доступных сэмплеров
samplers = sd_api.get_samplers()
print(f"Доступные сэмплеры: {[s['name'] for s in samplers]}")

# Получить список доступных моделей
models = sd_api.get_models()
print(f"Доступные модели: {[m['model_name'] for m in models]}")
Параметры API
Основные параметры генерации
prompt (str): Текст-запрос для генерации изображения

negative_prompt (str): Что исключить из генерации

width/height (int): Размеры изображения (по умолчанию 512x512)

steps (int): Количество шагов генерации (20-50)

cfg_scale (float): Степень следования промпту (7-12)

sampler_name (str): Алгоритм семплирования
