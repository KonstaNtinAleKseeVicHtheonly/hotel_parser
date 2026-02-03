import json
#логгирование
from logger.logger_configuration import setup_logging 
import aiofiles

logger = setup_logging()


class FileReaderSync:
    '''содержит меоды для синхронного чтения из файлах в различных вариациях'''
    # синхронные скрипты
    @classmethod 
    def text_reader(cls,path:str)->str|bool:
        '''читает инфу по указанному пути'''
        try:
            with open(path,encoding='utf-8') as file:
                info = file.read()
                logger.info("инфа успешно найдена")
                return info
        except Exception as err:
            logger.warning(f"при чтении инфы  в  {path}, произошла ошибка {err}")
            return False

    @classmethod
    def json_reader(cls,path:str)->dict|bool:
        try:
            with open(path,encoding='utf-8') as file:
                info = json.load(file)
                logger.info("инфа успешно найдена")
                return info
        except Exception as err:
            logger.warning(f"при чтении инфы  в  {path}, произошла ошибка {err}")
            return False

class FileReaderAsync:
    '''содержит меоды для синхронного чтения из файлах в различных вариациях'''
    # асинхронные скрипты
    @classmethod
    async def async_read_info_html(cls,path,content:str):
        '''асинхроннно записывает html файлы по указанному пути'''
        try:
            async with aiofiles.open(path,mode='r', encoding='utf-8') as async_file:
                info = await async_file.read(content)
                logger.info(f"Успешно найдена: {path}")
                return info 
        except Exception as err:
            logger.warning(f"при записи инфы на {path}, произошла ошибка {err}")
            return False
            