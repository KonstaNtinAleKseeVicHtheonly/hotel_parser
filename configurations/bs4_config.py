from dotenv import load_dotenv
import os
from fake_useragent import UserAgent



fake_ua = UserAgent(os='Windows')

load_dotenv()


proxies = {
    'http': f"socks5://{os.getenv('proxy_total_url')}",
    'https': f"socks5://{os.getenv('proxy_total_url')}"
}

headers = {
        'User-Agent': fake_ua.random,
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'ru-RU,ru;q=0.8,en-US;q=0.5,en;q=0.3',
        'Accept-Encoding': 'gzip, deflate',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
        'Cache-Control': 'max-age=0'
    }
