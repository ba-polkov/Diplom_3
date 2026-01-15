from page_objects.feed_page import FeedPage
from page_objects.main_page import MainPage
from locators.feed_page_locators import *
import allure

class TestFeedPage:
    @allure.title ('Проверка увеличения счетчика Выполнено за все время при создании нового заказа')
    def test_changes_counter_for_quantity_of_orders_success(self, driver, set_user_tokens):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        
        main_page.go_to_feed()
        
        order_count_1=feed_page.get_quantity_of_orders_as_int()
        
        main_page.go_to_constructor()
        main_page.login_from_main()
        main_page.add_ingredient_to_order()
        main_page.place_order()
        main_page.close_order_confirmation()
        main_page.go_to_feed()
        feed_page.wait_for_order_count_to_increase(order_count_1)
        order_count_2 = feed_page.get_quantity_of_orders_as_int()
        
        assert order_count_1 < order_count_2
        
    @allure.title('Проверка увеличения счетчика Выполнено за сегодня при создании нового заказа')
    def test_changes_counter_for_daily_quantity_pf_orders_success(self, driver, set_user_tokens):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        
        main_page.go_to_feed()
        order_count_1 = feed_page.get_daily_quantity_of_orders_as_int()
        main_page.go_to_constructor()
        main_page.login_from_main()
        main_page.add_ingredient_to_order()
        main_page.place_order()
        main_page.close_order_confirmation()
        main_page.go_to_feed()
        
        feed_page.wait_for_daily_order_count_to_increase(order_count_1)
        order_count_2 = feed_page.get_daily_quantity_of_orders_as_int()
        
        assert order_count_1 < order_count_2
        
    @allure.title('Проверка отображения номера нового заказа в разделе В работе')
    def test_displaying_new_order_in_progress_feed_success(self, driver, set_user_tokens):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        main_page.click_on_button_login_in_main()
        main_page.drag_and_drop_ingredient_to_order()
        main_page.click_on_button_make_order()
        new_order_id = main_page.get_number_of_order_in_modal_confirmation()
        main_page.click_on_button_close_confirmation_modal()
        main_page.click_header_feed_button()
        
        assert feed_page.get_order_number_in_feed_progress_section() == '0'+new_order_id