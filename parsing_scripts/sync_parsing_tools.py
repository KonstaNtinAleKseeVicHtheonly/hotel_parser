# настройка логгера 
from logger.logger_configuration import setup_logging
# ошибки
from selenium.common.exceptions import TimeoutException, ElementNotInteractableException, NoSuchElementException
# взаимодействие со тсраницей
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
# утилиты
import time
import random
#контекстные утилиты
from context_tools.write_tools import FileWriterSync

# парсинг





logger = setup_logging() 


def parse_all_countreis_to_visit(url:str,browser,path_to_load:str):
        '''по всем страница сскролит и парсит все сттаны в которые можно поехать в турах'''
        try:
            browser.get(url)
            time.sleep(2)
            action = ActionChains(browser)
            all_countries_to_visit_raw= set()
            iteration_counter = 0
            while True:
                    next_action = browser.find_elements(By.CLASS_NAME, "pagination-next") 
                    if not len(next_action): # значит последняя страница т.к там нет кнопки next
                        prev_button = browser.find_element(By.CLASS_NAME, "pagination-prev")
                        action.scroll_to_element(prev_button).perform()
                        current_countries_to_visit = [div.text for div in browser.find_elements(By.CLASS_NAME, 'tag__item')]
                        all_countries_to_visit_raw.update(current_countries_to_visit)
                        logger.info("взяли страны с последней страницы")
                        break
                    # действия для всех страниц кроме последней
                    action.scroll_to_element(next_action[0]).perform()
                    current_countries_to_visit = [div.text for div in browser.find_elements(By.CLASS_NAME, 'tag__item')]
                    all_countries_to_visit_raw.update(current_countries_to_visit)
                    iteration_counter += 1
                    logger.info(f"Взяли страны с страницы {iteration_counter}")
                    next_action[0].click()
                    time.sleep(random.randint(1,2))
            logger.info(f"спсиок собранных стран {all_countries_to_visit_raw}")
            logger.info("запись спаршенных стран в файл countries_to_visit")
            all_countries_to_visit_final = "\n".join(str(x) for x in all_countries_to_visit_raw)# из множество в строку для записи
            FileWriterSync.write_info_html(path_to_load, all_countries_to_visit_final)
            return True
        except Exception as err:
            logger.warning(f"Ошибка произошла при парсинге стран {err}")
            return False
        
        
    
      
def parse_current_resort(resort_web_element):
    '''принимает div блок теущего курорта, извлекает и возвращает инфу из него в видел словаря с страной, ссылкой  и описанием'''
    resort_info_dict = {}
    resort_info_dict["resort_info"] = [p.text.strip() for p in resort_web_element.find_elements(By.CLASS_NAME, "reviews-travel__text")]
    resort_info_dict["resort_url"] = resort_web_element.find_element(By.CLASS_NAME, "reviews-travel__title").get_attribute('href')
    return resort_info_dict
    
def parse_all_preferable_resorts(browser,url,preferable_countries,path_to_load_info):
    '''по указанным страннам на переданном сайте и собирает инфу по указанным отелям и сохраняет из в json словарь по указанному пути(path_to_load_info)'''
    browser.get(url)
    time.sleep(2)
    action = ActionChains(browser)
    total_resort_info = {}
    iteration_counter = 0
    while True:
                next_action = browser.find_elements(By.CLASS_NAME, "pagination-next") 
                if not len(next_action): # значит последняя страница т.к там нет кнопки next
                    prev_button = browser.find_element(By.CLASS_NAME, "pagination-prev")
                    action.scroll_to_element(prev_button).perform()
                    current_resorts_to_visit = browser.find_elements(By.CLASS_NAME, "reviews-travel__item") # все блоки с курортами на текущей странице
                    for current_resort in current_resorts_to_visit:
                        try:
                            current_resort_location = current_resort.find_element(By.CLASS_NAME, "tag__item").text 
                            if current_resort_location in preferable_countries: # подходит ли нам страна текущего курорта
                                logger.info(f"парсинг курорта в локаци {current_resort_location}")
                                current_resort_parsed_info = parse_current_resort(current_resort)
                                total_resort_info.setdefault(current_resort_location,[]).append(current_resort_parsed_info)
                        except NoSuchElementException:
                            continue
                    logger.info("Это была последняя страница")
                    break
                # действия для всех страниц кроме последней
                action.scroll_to_element(next_action[0]).perform()
                current_resorts_to_visit = browser.find_elements(By.CLASS_NAME, "reviews-travel__item") # все блоки с курортами на текущей странице
                for current_resort in current_resorts_to_visit:
                    try:
                        current_resort_location = current_resort.find_element(By.CLASS_NAME, "tag__item").text 
                        if current_resort_location in preferable_countries: # подходит ли нам страна текущего курорта
                            logger.info(f"парсинг курорта в локаци {current_resort_location}")
                            current_resort_parsed_info = parse_current_resort(current_resort)
                            total_resort_info.setdefault(current_resort_location,[]).append(current_resort_parsed_info)
                    except NoSuchElementException:
                        continue
                iteration_counter += 1
                logger.info(f"Переход на страницу {iteration_counter}")
                next_action[0].click()
                time.sleep(random.randint(1,2))
    logger.info(f"спсиок отобранных курортов {total_resort_info}")
    logger.info("запись собранныхв файл resorts_to_visit")
    FileWriterSync.write_info_json(path_to_load_info, total_resort_info)
    return True