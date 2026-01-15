from page_objects.base_page import BasePage
from locators.feed_page_locators import FeedPageLocators
import allure


class FeedPage(BasePage):
    @allure.step('Получиение заголовка раздела заказов')
    def get_text_on_title_of_orders_list(self):
        return self.get_text_on_element(FeedPageLocators.title_of_orders_feed)

    @allure.step('Клик по первому\последнему заказу в ленте')
    def click_on_order_card(self):
        self.wait_visibility_of_element(FeedPageLocators.order_in_feed)
        self.click_on_element(FeedPageLocators.order_in_feed)

    @allure.step('Получение заголовка окна с деталями заказа')
    def get_text_on_title_of_modal_order(self):
        return self.get_text_on_element(FeedPageLocators.title_of_modal_order)

    @allure.step('Получение количества заказов, выполненных за все время')
    def get_quantity_of_orders(self):
        self.find_element_with_wait(FeedPageLocators.quantity_of_orders)
        return self.get_text_on_element(FeedPageLocators.quantity_of_orders)

    @allure.step('Получение количество заказов, выполненных за сегодня')
    def get_daily_quantity_of_orders(self):
        self.find_element_with_wait(FeedPageLocators.daily_quantity_of_orders)
        return self.get_text_on_element(FeedPageLocators.daily_quantity_of_orders)

    @allure.step('Проверка номера заказа в списке ленты')
    def check_id_order_in_feed(self, order_id):
        locator = FeedPageLocators.id_order_card_in_feed_with_substitutions
        locator_with_order_id = (locator[0], locator[1].format(order_id=order_id))
        self.find_element_with_wait(locator_with_order_id)
        return self.check_displaying_of_element(locator_with_order_id)

    @allure.step('Получение номера последнего заказа в разделе "В работе"')
    def get_order_number_in_feed_progress_section(self):
        return self.get_text_on_element(FeedPageLocators.number_of_order_in_progress)
    
    @allure.step('Получение общего количества заказаов и преобразование в int')
    def get_quantity_of_orders_as_int(self):
        return int(self.get_quantity_of_orders())
    
    @allure.step('Извлечение общего счетчика кол-ва заказов')
    def get_quantity_of_orders(self):
        element = self.wait_for_elements_presence(FeedPageLocators.quantity_of_orders)
        return element.text
    
    @allure.step('Ожидание увеличения счетчика общего кол-ва заказов')
    def wait_for_order_count_to_increase(self, previous_cont):
        self.wait_for_conditions(
            lambda d: int(self.get_quantity_of_orders()) > previous_cont)
        
    @allure.step('Извлечение дневного счетчика кол-ва заказов')
    def get_daily_quantity_of_orders(self):
        element = self.wait_for_elements_presence(FeedPageLocators.daily_quantity_of_orders)
        return element.text
    
    @allure.step('Получение дневного количества заказаов и преобразование в int')
    def get_daily_quantity_of_orders_as_int(self):
        return int(self.get_daily_quantity_of_orders())
    
    @allure.step('Ожидание увеличения счетчика дневного кол-ва заказов')
    def wait_for_daily_order_count_to_increase(self, previous_count, timeout=20):
        self.wait_for_condition(
            lambda d: int(self.get_daily_quantity_of_orders()) > previous_count, timeout=timeout)
    

