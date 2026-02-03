from logger.logger_configuration import setup_logging
import json
import csv
import aiofiles
import os
from img2pdf import convert 
logger = setup_logging()


# синхронные скрипты


class FileWriterSync:
    '''Класс с Синхроными! методами для записи инфы в разных вариантах:json, csv,html, binary'''
    @classmethod
    def write_image(cls,path:str,image_data:bytes):
        try:
            with open(path, 'wb') as file:
                file.write(image_data)
            logger.info(f"Фотка  успешно записана по пути{path}")
            return True
        except Exception as err:
            logger.warning(f"при записи инфы на {path}, произошла ошибка {err}")
            return False
    @classmethod
    def write_info_html(cls,path:str,content:str):
        '''записывает инфу с спаршенной странице по указанному адресу в html формате'''
        try:
            with open(path, 'w', encoding='utf-8') as file:
                file.write(content)
            logger.info(f"инфа успешно записана по пути{path}")
            return True
        except Exception as err:
            logger.warning(f"при записи инфы на {path}, произошла ошибка {err}")
            return False
    @classmethod 
    def write_info_json(cls,path:str,content:dict):
        '''записывает инфу с спаршенной странице по указанному адресу в html формате'''
        try:
            if os.path.exists(path):
                mode = 'a'
            else:
                mode = 'w'
            with open(path, mode=mode, encoding='utf-8') as file:
                    json.dump(content, file,indent=4,ensure_ascii=False)
                    
            logger.info(f"инфа успешно записана по пути{path}")
            return True
        except Exception as err:
            logger.warning(f"при записи инфы на {path}, произошла ошибка {err}")
            return False

    @classmethod
    def write_info_csv(cls,path:str, headers:list,content:list)->str|bool:
        '''на вход также подать заголовки для определения столбцов в csv файле'''
        try:
            with open(path, 'a', encoding='utf-8-sig', newline='') as file:
                writer = csv.writer(file, 
                        delimiter='|', 
                        quotechar='"',  
                        quoting=csv.QUOTE_MINIMAL,
                        lineterminator='\n')
                writer.writerow(headers)# запись заголовков
                for string in content:
                    writer.writerow(string) # запись инфы о продуктах
            logger.info(f"инфа успешно записана по пути{path}")
            return True
        except Exception as err:
            logger.warning(f"при записи инфы на {path}, произошла ошибка {err}")
            return False
    @classmethod
    def write_info_pdf(cls,path_to_load:str,imgs_path_list:list)->bool:
        '''записыывает фотки в pfg формат, на вход принимает список с путями до изображений'''
        try:
            with open(path_to_load, 'wb') as file:
                file.write(convert(imgs_path_list))
            logger.info(f"инфа успешно записана по пути{path_to_load}")
            return True
        except Exception as err:
            logger.warning(f"при записи инфы на {path_to_load}, произошла ошибка {err}")
            return False
        
        
class FileWriterAsync:
    '''Класс с Асинхроными! методами для записи инфы в разных вариантах:json, csv,html, binary'''
    @classmethod
    # асинхронные скрипты
    async def async_write_info_html(cls,path,content:str):
        '''асинхроннно записывает html файлы по указанному пути'''
        try:
            async with aiofiles.open(path,mode='w', encoding='utf-8') as async_file:
                await async_file.write(content)
                logger.info(f"Успешно сохранен: {path}")
                return True
        except Exception as err:
            logger.warning(f"при записи инфы на {path}, произошла ошибка {err}")
            return False
    @classmethod 
    async def async_write_info_json(cls,path,content:dict):
        '''асинхроннно записывает dict файлы по указанному пути'''
        
        try:
            if os.path.exists(path):# кастомные настроки на запись и дополнение # перенастроить при необходиомости
                mode = 'a'
            else:
                mode = 'w'
            async with aiofiles.open(path,mode=mode, encoding='utf-8') as async_file:
                json_content = json.dumps(
                content, 
                ensure_ascii=False, 
                indent=2            # для читаемого форматирования
                )# сериализуем словарь в строку
                
                await async_file.write(json_content) # записывает строку
                logger.info(f"Успешно сохранен: {path}")
                return True
        except Exception as err:
            logger.warning(f"при записи инфы на {path}, произошла ошибка {err}")
            return False
            