import time
from time import sleep
from pages.books_page import SearchPage



from conftest import driver
from pages.books_page import SearchPage

def test_book(driver):
    driver.get("https://knigamir.uz/ru")
    books_page = SearchPage(driver)
    time.sleep(5)
    books_page.click_btn_catalogue()
    time.sleep(5)
    books_page.click_btn_likecategory()
    time.sleep(5)
    books_page.click_btn_heart()
    time.sleep(5)
    books_page.click_btn_like()
    time.sleep(5)
    books_page.click_btn_basket()
    time.sleep(5)
    books_page.click_btn_order()
    time.sleep(5)
    books_page.click_btn_plus()
    time.sleep(5)
    books_page.click_btn_minus()
    time.sleep(5)
    books_page.click_btn_delete()
    time.sleep(5)
    books_page.input_search("Агата Кристи")
    time.sleep(5)
    books_page.click_btn_search()
    time.sleep(5)
    books_page.click_btn_chat()
    time.sleep(5)
    books_page.input_message("HELLO")
    time.sleep(5)
    books_page.click_btn_send()
    time.sleep(5)
    books_page.click_btn_telegram()
    time.sleep(5)
    books_page.click_btn_facebook()
    time.sleep(5)
    books_page.click_btn_instagram()
    time.sleep(5)