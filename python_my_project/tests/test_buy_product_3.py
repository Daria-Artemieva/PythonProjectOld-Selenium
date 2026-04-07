import allure

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.payment_page import PaymentPage
from pages.products_page import ProductsPage


@allure.description('Test buy product 3')
def test_buy_product_3(driver, set_group, set_up):
    login = LoginPage(driver)
    login.authorization()
    cart = CartPage(driver)
    cart.clean_cart()
    main_page = MainPage(driver)
    main_page.select_product_3()
    products = ProductsPage(driver)
    products.add_to_cart_product_3()
    checkout = CheckoutPage(driver)
    checkout.fill_shipping_info()
    payment = PaymentPage(driver)
    payment.final_payment()
