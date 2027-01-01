# Ejecución de pruebas Sprint 9
import data
import helpers
from pages import UrbanRoutesPage
from selenium.webdriver import DesiredCapabilities
from selenium import webdriver
from selenium.webdriver.common.keys import Keys

class TestUrbanRoutes:

    @classmethod
    def setup_class(cls):
        # no modificar
        capabilities = DesiredCapabilities.CHROME
        capabilities["goog:loggingPrefs"] = {'performance': 'ALL'}
        cls.driver = webdriver.Chrome()
        cls.driver.implicitly_wait(5)

        # Revisa que la URL no ha expirado
        if helpers.is_url_reachable(data.URBAN_ROUTES_URL):
            print("Conectado al servidor de Urban Routes")
        else:
            print("No se pudo conectar al servidor de Urban Routes")

    def test_set_route(self):

        # Abre la página para esta prueba usando el navegador compartido.
        self.driver.get(data.URBAN_ROUTES_URL)

        # Permite que el objeto de página acceda a ese mismo navegador.
        page = UrbanRoutesPage(self.driver)

        # Prepara la ruta antes de comprobar la dirección de origen.
        page.enter_locations(data.ADDRESS_FROM, data.ADDRESS_TO)
        assert page.get_from_location() == data.ADDRESS_FROM
        assert page.get_to_location() == data.ADDRESS_TO

    def test_select_plan(self):

        # Permite que el objeto de página acceda a ese mismo navegador.
        page = UrbanRoutesPage(self.driver)

        # Selecciona la tarifa comfort.
        page.click_taxi_button()
        page.click_comfort_card()
        assert page.get_selected_fare_card_text()=="Comfort"

    def test_fill_phone_number(self):
        # This function fills the phone number Agregar en S9
        page = UrbanRoutesPage(self.driver)
        page.click_add_telephone_button()
        page.enter_phone_number(data.PHONE_NUMBER)
        page.click_next_phone_number_button()
        code=helpers.retrieve_phone_code(self.driver)
        print(code)
        page.enter_sms_code(code)
        page.click_confirm_phone_button()
        # assert (Texto del boton de telefono coincide con data.PHONE_NUMBER)
        assert data.PHONE_NUMBER == page.get_saved_phone_number()


    def test_fill_card(self):
        # This function fills the card Agregar en S9
        page = UrbanRoutesPage(self.driver)
        page.click_add_payment_button()
        page.click_add_card_button()
        page.enter_card_number(data.CARD_NUMBER)
        page.enter_card_code(data.CARD_CODE)
        page.enter_card_code( Keys.TAB)
        page.click_confirm_add_card_button()
        page.click_close_card_modal_button()
        # assert (Metodo de pago seleccionado es la tarjeta agregada)
        assert page.get_saved_payment_type()=="Tarjeta"
        saved_payment=page.get_saved_payment_type()
        print(saved_payment)
        #assert (Numero de la tarjeta agregada coincide con data.CARD_NUMBER
        assert page.get_card_number() == data.CARD_NUMBER
        #page.click_close_card_modal_button()

    def test_comment_for_driver(self):
        page = UrbanRoutesPage(self.driver)
        page.enter_comment(data.MESSAGE_FOR_DRIVER)
        assert page.get_comment()==data.MESSAGE_FOR_DRIVER

    def test_order_blanket_and_handkerchiefs(self):
        # This function orders a blanket Agregar en S9
        page = UrbanRoutesPage(self.driver)
        page.click_blanket_button()
        assert page.get_blanket_switch_state()==True

    def test_order_2_ice_creams(self):
        # Agregar function orders icecream en S9
        page = UrbanRoutesPage(self.driver)
        for _ in range(2):
            # Agregar en S9
            page.click_ice_cream_plus_button()
        assert page.get_ice_cream_count()=="2"


    def test_car_search_model_appears(self):
        # this function test a car seach model Agregar en S9
        page = UrbanRoutesPage(self.driver)
        page.click_order_taxi_button()
        assert page.is_car_search_modal_visible()==True

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()