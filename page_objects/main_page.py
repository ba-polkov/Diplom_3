from page_objects.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from locators.feed_page_locators import FeedPageLocators
import allure


class MainPage(BasePage):
    @allure.step('Клик по кнопке перехода в личный кабинет в хэдере')
    def click_on_personal_account_in_header(self):
        self.wait_visibility_of_element(MainPageLocators.button_personal_account)
        self.click_on_element(MainPageLocators.button_personal_account)

    @allure.step('Клик по кнопке "Лента заказов" в хэдере')
    def click_header_feed_button(self):
        self.wait_visibility_of_element(MainPageLocators.button_order_feed_in_header)
        self.click_on_element(MainPageLocators.button_order_feed_in_header)

    @allure.step('Переход на страницу конструктора')
    def click_on_button_constructor(self):
        self.wait_visibility_of_element(MainPageLocators.header_of_page_constructor)
        self.click_on_element(MainPageLocators.header_of_page_constructor)

    @allure.step('Получение главного заголовка конструктора')
    def get_text_on_title_of_constructor(self):
        return self.get_text_on_element(MainPageLocators.constructor_title)

    @allure.step('Клик по кнопке "Войти в аккаунт" на главной')
    def click_on_button_login_in_main(self):
        self.click_on_element(MainPageLocators.button_login_in_main)

    @allure.step('Проверка отображение окна о создании заказа')
    def check_displaying_of_confirmation_modal_of_order(self):
        self.wait_visibility_of_element(MainPageLocators.confirmation_modal_of_order)
        return self.check_displaying_of_element(MainPageLocators.confirmation_modal_of_order)

    @allure.step('Клик по ингредиенту')
    def click_on_ingredient(self):
        self.wait_visibility_of_element(MainPageLocators.ingredient_1)
        self.click_on_element(MainPageLocators.ingredient_1)

    @allure.step('Проверка отображение окна "Детали ингредиента"')
    def check_displaying_of_modal_details(self):
        self.wait_visibility_of_element(MainPageLocators.header_of_modal_details)
        return self.check_displaying_of_element(MainPageLocators.header_of_modal_details)

    @allure.step('Проверка, что окно "Детали ингредиента" не отображается')
    def check_not_displaying_of_modal_details(self):
        self.wait_for_closing_of_element(MainPageLocators.header_of_modal_details)
        if not self.check_displaying_of_element(MainPageLocators.header_of_modal_details):
            return True

    @allure.step('Закрытие окна "Детали ингредиента"')
    def close_modal(self):
        self.wait_visibility_of_element(MainPageLocators.button_close_modal)
        self.click_on_element(MainPageLocators.button_close_modal)

    @allure.step('Добавить интгридиенты')
    def drag_and_drop_ingredient_to_order(self):
        source_element = self.find_element_with_wait(MainPageLocators.burger_ingredient)
        target_element = self.find_element_with_wait(MainPageLocators.place_for_ingredients)
        self.drag_and_drop_element(source_element, target_element)

    @allure.step('Получение количества ингредиентов')
    def get_count_of_ingredients(self):
        return self.get_text_on_element(MainPageLocators.count_of_ingredient)

    @allure.step('Клик по кнопке создания заказа')
    def click_on_button_make_order(self):
        self.click_on_element(MainPageLocators.button_make_order)

    @allure.step('Проверка отображения окна о создании заказа')
    def check_displaying_of_confirmation_modal_of_order(self):
        return self.check_displaying_of_element(MainPageLocators.confirmation_modal_of_order)

    @allure.step('Получение номера в окне о создании заказа')
    def get_number_of_order_in_modal_confirmation(self):
        self.wait_for_element_to_change_text(MainPageLocators.number_of_order_in_modal_confirmation, '9999')
        return self.get_text_on_element(MainPageLocators.number_of_order_in_modal_confirmation)

    @allure.step('Клик по кнопке закрытия окна о создании заказа')
    def click_on_button_close_confirmation_modal(self):
        self.check_element_is_clickable(MainPageLocators.button_close_confirmation)
        self.click_on_element(MainPageLocators.button_close_confirmation)
    
    @allure.step('переход на страницу заказов с ожиданием')
    def go_to_feed(self):
        self.click_header_feed_button()
        self.wait_for_elements_presence(FeedPageLocators.quantity_of_orders)

    @allure.step('Переход на страницу конструктора бургеров')
    def go_to_constructor(self):
        self.click_on_button_constructor()

    @allure.step('Выполнение входа в аккаунт')
    def login_from_main(self):
        self.click_on_button_login_in_main()

    @allure.step('Добавление ингредиентов в заказ')
    def add_ingredient_to_order(self):
        self.drag_and_drop_ingredient_to_order()

    @allure.step('Оформление заказа')
    def place_order(self):
        self.click_on_button_make_order()

    @allure.step('Закрытие модального окна подтверждения заказа')
    def close_order_confirmation(self):
        self.click_on_button_close_confirmation_modal()
