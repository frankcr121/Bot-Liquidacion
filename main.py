from playwright.sync_api import sync_playwright
from  lib_resources.co_principal import *

def main():
    with sync_playwright() as p:
        rutaDir = "C:/tmp/bot-liquidacion"
        browser = p.chromium.launch_persistent_context(rutaDir, headless=False)  
        page = browser.new_page()
        iniciar_proceso(page)

main()
        
