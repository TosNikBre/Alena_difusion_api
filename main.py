import requests
import base64
from typing import List, Dict, Optional
import json

class StableDiffusionAPI:
    """
    Класс для работы с Stable Diffusion API
    """
    
    def __init__(self, base_url: str = "http://127.0.0.1:7860"):
        """
        Инициализация API клиента
        
        Args:
            base_url (str): Базовый URL Stable Diffusion WebUI
        """
        self.base_url = base_url
        self.api_url = f"{base_url}/sdapi/v1"
    
    def generate_image(
        self,
        prompt: str="Cat",
        negative_prompt: str = "",
        width: int = 512,
        height: int = 512,
        steps: int = 20,
        cfg_scale: float = 7.0,
        sampler_name: str = "DPM++ 2M",
        seed: int = -1,
        batch_size: int = 1,
        styles: Optional[List[str]] = None,
        **kwargs
    ) -> Dict:
        """
        Генерация изображения по текстовому описанию
        
        Args:
            prompt (str): Текст-запрос для генерации
            negative_prompt (str): Что исключить из генерации
            width (int): Ширина изображения
            height (int): Высота изображения
            steps (int): Количество шагов генерации
            cfg_scale (float): Степень следования промпту
            sampler_name (str): Алгоритм семплирования
            seed (int): Зерно генерации (-1 для случайного)
            batch_size (int): Количество изображений
            styles (List[str]): Стили для применения
            **kwargs: Дополнительные параметры
        
        Returns:
            Dict: Ответ от API с информацией и изображениями
        """
        
        # Базовые параметры
        payload = {
            "prompt": prompt,
            "negative_prompt": negative_prompt,
            "width": width,
            "height": height,
            "steps": steps,
            "cfg_scale": cfg_scale,
            "sampler_name": sampler_name,
            "seed": -1,
            "batch_size": batch_size,
            "n_iter": 1,
            "sampler_index": sampler_name,
        }
        
        # Добавляем опциональные параметры
        if styles:
            payload["styles"] = styles
        
        # Добавляем дополнительные параметры
        payload.update(kwargs)
        
        try:
            # Отправляем запрос на генерацию
            response = requests.post(
                url=f'{self.api_url}/txt2img', 
                json=payload,
                timeout=300
            )
            response.raise_for_status()
            
            return response.json()
            
        except requests.exceptions.RequestException as e:
            print(f"Ошибка при запросе к API: {e}")
            return {}
    
    def save_image(self, image_data: str, filepath: str) -> bool:
        """
        Сохранение изображения из base64 строки
        
        Args:
            image_data (str): Base64 строка с изображением
            filepath (str): Путь для сохранения файла
        
        Returns:
            bool: Успешно ли сохранен файл
        """
        try:
            with open(filepath, 'wb') as f:
                f.write(base64.b64decode(image_data))
            print(f"Изображение сохранено: {filepath}")
            return True
        except Exception as e:
            print(f"Ошибка при сохранении изображения: {e}")
            return False
    
    def generate_and_save(
        self, 
        prompt: str, 
        output_path: str, 
        **kwargs
    ) -> bool:
        """
        Генерация и сохранение изображения в одну операцию
        
        Args:
            prompt (str): Текст-запрос для генерации
            output_path (str): Путь для сохранения результата
            **kwargs: Дополнительные параметры для generate_image
        
        Returns:
            bool: Успешно ли выполнена операция
        """
        result = self.generate_image(prompt, **kwargs)
        
        if result and 'images' in result and result['images']:
            return self.save_image(result['images'][0], output_path)
        
        return False
    
    def get_samplers(self) -> List[Dict]:
        """Получить список доступных сэмплеров"""
        try:
            response = requests.get(f'{self.api_url}/samplers')
            return response.json()
        except:
            return []
    
    def get_models(self) -> List[Dict]:
        """Получить список доступных моделей"""
        try:
            response = requests.get(f'{self.api_url}/sd-models')
            return response.json()
        except:
            return []

    
    # Пример
#sd_api = StableDiffusionAPI()
#success = sd_api.generate_and_save(
#  prompt="cute puppy playing in the garden, masterpiece, high quality",
#  output_path="E:/puppy.png",
#  width=512,
#  height=512,
#  steps=50,s
#  cfg_scale=7.5
#    )
