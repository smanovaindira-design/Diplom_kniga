from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException

class SearchPage:
    def __init__(self, driver):
        self.driver = driver
        self.search = (By.ID, "searchInputDesktop")
        self.btn_search = (By.CSS_SELECTOR, "#__next > header > div.header-middle.sticky-header > div.container.search > div.header-center > div > div.header-search.header-search-extended.header-search-visible.header-search-no-round.search-box > form > div > button")
        self.btn_catalogue = (By.CSS_SELECTOR,"#__next > header > div.header-middle.sticky-header > div.container.search > div.header-left > div > button")
        self.btn_likecategory = (By.CSS_SELECTOR,"#__next > header > div.header-middle.sticky-header > div.container.search > div.header-left > div > div > div > div > div > nav > ul > li:nth-child(10)")
        self.btn_heart = (By.CSS_SELECTOR,"#__next > div.main-wrapper > div.Style__StyleWrapper-sc-9gijj3-0.fQFrVD > div > div > div > div > div.col-lg-9.skeleton-body.skel-shop-products.loaded > div.Style__StyleWrapper-sc-o8cgbc-0.iXcWrn > div.products.mb-3 > div.infinite-scroll-component__outerdiv > div > div:nth-child(1) > div > div > div.product-header.extended > div > button > div")
        self.btn_like = (By.CSS_SELECTOR,"#__next > header > div.header-middle.sticky-header > div.container.search > div.header-right > a")
        self.btn_basket = (By.CSS_SELECTOR,"#__next > div.main-wrapper > div > div > div.row.p-0.m-0.mt-2 > div > div > div > div.body-product > div > div.title-brand-price > div.action-product > div > div > button")
        self.btn_order =(By.CSS_SELECTOR,"#__next > header > div.header-middle.sticky-header > div.container.search > div.header-right > div.dropdown.cart-dropdown.cart-menu-three > a")
        self.btn_plus =(By.CSS_SELECTOR,"#__next > div.main-wrapper > div > div > div > div > div > div.row.all-sides > div.col-lg-9.col-12.left-side > div > div > div > div > div.cart-product-actions.col-lg-6.col-12.ml-auto > div > div.cart_actions > div > div > div > button:nth-child(3)")
        self.btn_minus =(By.CSS_SELECTOR,"#__next > div.main-wrapper > div > div > div > div > div > div.row.all-sides > div.col-lg-9.col-12.left-side > div > div > div > div > div.cart-product-actions.col-lg-6.col-12.ml-auto > div > div.cart_actions > div > div > div > button:nth-child(1)")
        self.btn_delete =(By.CSS_SELECTOR,"#__next > div.main-wrapper > div > div > div > div > div > div.row.all-sides > div.col-lg-9.col-12.left-side > div > div > div > div > div.cart-product-actions.col-lg-6.col-12.ml-auto > div > div.cart_actions > button")
        self.btn_chat =(By.CSS_SELECTOR,"#jvLabelWrap > jdiv.hoverArea__cAX6s")
        self.message =(By.CSS_SELECTOR,"#jcont > jdiv.main__tjWc0 > jdiv.input__rHlH7.show__ue2YG > jdiv > jdiv.input__xUW80 > jdiv > jdiv.tdTextarea__Y7FKF.__filedisabled__EiFk8 > textarea")
        self.btn_send =(By.CSS_SELECTOR,"#jcont > jdiv.main__tjWc0 > jdiv.input__rHlH7.show__ue2YG > jdiv > jdiv.input__xUW80 > jdiv > jdiv:nth-child(2) > jdiv")
        self.btn_telegram =(By.CSS_SELECTOR,"#__next > div.Style__StyleWrapper-sc-1nenw6t-0.hcyjYG > footer > div.footer-middle > div > div > div.widget.widget-about > div.mt-auto.mb-2.social-links-block.d-none > div > a:nth-child(1)")
        self.btn_facebook =(By.CSS_SELECTOR,"#__next > div.Style__StyleWrapper-sc-1nenw6t-0.hcyjYG > footer > div.footer-middle > div > div > div.widget.widget-about > div.mt-auto.mb-2.social-links-block.d-none > div > a:nth-child(2) > div")
        self.btn_instagram =(By.CSS_SELECTOR,"#__next > div.Style__StyleWrapper-sc-1nenw6t-0.hcyjYG > footer > div.footer-middle > div > div > div.widget.widget-about > div.mt-auto.mb-2.social-links-block.d-none > div > a:nth-child(3) > div")


    def input_search(self,book):
        wait = WebDriverWait(self.driver, timeout=10)
        wait.until(EC.presence_of_element_located(self.search)).send_keys(book)

    def click_btn_search(self):
        wait = WebDriverWait(self.driver, timeout=10)
        wait.until(EC.element_to_be_clickable(self.btn_search)).click()

    def click_btn_catalogue(self):
        wait = WebDriverWait(self.driver, timeout=10)
        wait.until(EC.element_to_be_clickable(self.btn_catalogue)).click()

    def click_btn_likecategory(self):
        wait = WebDriverWait(self.driver, timeout=10)
        wait.until(EC.element_to_be_clickable(self.btn_likecategory)).click()

    def click_btn_heart(self):
        wait =WebDriverWait(self.driver,timeout=10)
        wait.until(EC.element_to_be_clickable(self.btn_heart)).click()

    def click_btn_like(self):
        wait =WebDriverWait(self.driver,timeout=10)
        wait.until(EC.element_to_be_clickable(self.btn_like)).click()

    def click_btn_basket(self):
        wait =WebDriverWait(self.driver,timeout=10)
        wait.until(EC.element_to_be_clickable(self.btn_basket)).click()

    def click_btn_order(self):
        wait =WebDriverWait(self.driver,timeout=10)
        wait.until(EC.element_to_be_clickable(self.btn_order)).click()

    def click_btn_plus(self):
        wait =WebDriverWait(self.driver,timeout=10)
        wait.until(EC.element_to_be_clickable(self.btn_plus)).click()

    def click_btn_minus(self):
        wait =WebDriverWait(self.driver,timeout=10)
        wait.until(EC.element_to_be_clickable(self.btn_minus)).click()

    def click_btn_delete(self):
        wait =WebDriverWait(self.driver,timeout=10)
        wait.until(EC.element_to_be_clickable(self.btn_delete)).click()

    def click_btn_chat(self):
        wait =WebDriverWait(self.driver,timeout=10)
        wait.until(EC.element_to_be_clickable(self.btn_chat)).click()

    def input_message(self, message):
        wait = WebDriverWait(self.driver, timeout=10)
        wait.until(EC.presence_of_element_located(self.message)).send_keys(message)

    def click_btn_send(self):
        wait = WebDriverWait(self.driver, timeout=10)
        wait.until(EC.element_to_be_clickable(self.btn_send)).click()


    def click_btn_telegram(self):
        wait = WebDriverWait(self.driver, timeout=10)
        wait.until(EC.element_to_be_clickable(self.btn_telegram)).click()

    def click_btn_facebook(self):
        wait = WebDriverWait(self.driver, timeout=10)
        wait.until(EC.element_to_be_clickable(self.btn_facebook)).click()

    def click_btn_instagram(self):
        wait = WebDriverWait(self.driver, timeout=10)
        wait.until(EC.element_to_be_clickable(self.btn_instagram)).click()


