# настройка логгера 
from logger.logger_configuration import setup_logging
# скрипты парсинга
from parsing_scripts.sync_parsing_tools import parse_all_countreis_to_visit, parse_all_preferable_resorts
# селениум
from configurations.selenium_config import setup_undetected_driver_with_proxy,setup_simple_driver_with_proxy
# класс контекстной утилиты
from context_tools.write_tools import FileWriterSync
from context_tools.reader_tools import FileReaderSync



logger = setup_logging() 

hotel_host_sales_url = "https://tury.ru/deals/?cat=1" # ссылка на каталог с фотками журнала
            
      
def main_2():
    # поиск и запись всех стран в которые можно сгонять
    # with setup_undetected_driver_with_proxy() as browser:
        # parse_all_countreis_to_visit(url="https://tury.ru/deals/?cn=0&ct=&cat=&txt_geo=&srch=&s=0",browser=browser,path_to_load=r"D:\vsc\projects\real_parsing_projects\hotel_info_parsing\info_rom_site\countries_to_visit.txt")
    # с этого же сайта парсим курорты по подходящим нам странам и сохраняем в json формате в казанный файл
    try:
        with setup_undetected_driver_with_proxy() as browser:
            url="https://tury.ru/deals/?cn=0&ct=&cat=&txt_geo=&srch=&s=0"
            preferable_countries = FileReaderSync.text_reader(r"D:\vsc\projects\real_parsing_projects\hotel_info_parsing\info_rom_site\hot_sales\preferable_countries_to_visit.txt")
            path_to_load_info=r"D:\vsc\projects\real_parsing_projects\hotel_info_parsing\info_rom_site\final_info\resorts_to_visit.json"
            parse_all_preferable_resorts(browser=browser,url=url,preferable_countries=preferable_countries,path_to_load_info=path_to_load_info)
        logger.info("main_2 выполнен успешно")
        return True
    except Exception as err:
        logger.warning(f"ошибка в основном цикле main: {err}")
        return False




if __name__ == '__main__':
    logger.info("запуск main")
    print(main_2())
    logger.info("завершение main")


