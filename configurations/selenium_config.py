#логер
from logger.logger_configuration import setup_logging
# импорты для undected_driver
import undetected_chromedriver as uc
# импорт для обычного селениума
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
#useragent
from fake_useragent import UserAgent

logger = setup_logging()

def setup_undetected_driver_with_proxy():
    logger.info("подключение к chrome_undetected_driver")
    # Опции Chrome
    options = uc.ChromeOptions()
    # options.add_argument('--proxy-server=socks5://P7FQ8t:v9bpPd@168.81.236.73:8000')
    # options.add_argument('--proxy-server=https://P7FQ8t:v9bpPd@168.81.236.73:8000')
    ua = UserAgent()
    # User-Agent и другие настройки
    options.add_argument(f'--user-agent={ua.random}')  # случайный UA
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--disable-dev-shm-usage")
    
    
    return uc.Chrome(options=options)

def setup_simple_driver_with_proxy():
    logger.info("подключение к обычному selenium_google_driver")
    options = Options()
    ua = UserAgent()
    
    options.add_argument(f'--user-agent={ua.random}')
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--no-sandbox")
    options.add_experimental_option('excludeSwitches', ['enable-logging'])  # убираем логи
    
    # Убираем ChromeDriverManager - используем системный chromedriver
    return webdriver.Chrome(options=options)