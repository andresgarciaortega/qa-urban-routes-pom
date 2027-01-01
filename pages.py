#Page Object Model
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class UrbanRoutesPage:

    FROM_LOCATOR = (By.ID, "from")

    TO_LOCATOR = (By.ID, "to")

    COMFORT_LOCATOR = (
        By.XPATH,
        '//div[contains(text(), "Comfort")]')

    PERSONAL_OPTION_LOCATOR = (
        By.XPATH,
        "//div[contains(@class, 'mode') and text()='Personal']")

    TAXI_BUTTON=(
        By.XPATH,
        '//button[normalize-space(.)="Pedir un taxi"]')

    SELECTED_FARE_CARD=	(
        By.XPATH,
        '//div[@class="tcard active"]//div[@class="tcard-title"]')

    ADD_TELEPHONE_BUTTON=(
        By.XPATH,
        '//div[@class="np-button"]//div[contains(text(), "Número de teléfono")]')

    ENTER_PHONE_NUMBER_FIELD=(By.ID, 'phone')

    NEXT_PHONE_NUMBER_FIELD=(By.CSS_SELECTOR, '.full')

    SMS_CODE_FIELD=(By.ID, 'code')

    CONFIRM_PHONE_BUTTON=(
        By.XPATH,
        '//button[contains(text(), "Confirmar")]')

    SAVED_PHONE_NUMBER_LOCATOR=(By.CLASS_NAME, 'np-text')

    ADD_PAYMENT_BUTTON=(
        By.XPATH,
        '//div[@class="pp-button filled"]//div[contains(text(), "Método de pago")]')

    ADD_CARD_BUTTON=(
        By.XPATH,
        '//div[contains(text(), "Agregar tarjeta")]')

    CARD_NUMBER_FIELD=(By.ID, 'number')

    CARD_CODE_FIELD=(
        By.XPATH,
        '//input[@class="card-input" and @id="code"]')

    CONFIRM_ADD_CARD_BUTTON=(
        By.XPATH,
        '//button[contains(text(), "Agregar")]')

    CLOSE_CARD_MODAL_BUTTON=(
        By.XPATH,
        '//div[@class="payment-picker open"]//button[@class="close-button section-close"]')

    SAVED_PAYMENT_TYPE_LOCATOR=(By.CLASS_NAME, 'pp-value-text')

    COMMENT_FIELD=(By.ID, 'comment')

    BLANKET_BUTTON=(By.CLASS_NAME, 'switch')

    BLANKET_SWITCH_STATE=(By.CLASS_NAME, 'switch-input')

    ICE_CREAM_PLUS_BUTTON=(By.CLASS_NAME, 'counter-plus')

    ICE_CREAM_COUNT=(By.CLASS_NAME, 'counter-value')

    ORDER_TAXI_BUTTON=(By.CLASS_NAME, 'smart-button-wrapper')

    CAR_SEARCH_MODAL=(By.CLASS_NAME, 'order-body')

    DRIVE_ICON_LOCATOR = (By.CSS_SELECTOR, ".type.drive")

    BIKE_ICON_LOCATOR = (By.XPATH, "//img[contains(@src, 'bike')]/parent::div")

    BOOK_BUTTON_LOCATOR = (By.XPATH, "//div[@class='results-container']//button")

    CAMPING_LOCATOR = (
        By.XPATH, "//div[@class='tcard-title' and text()='Camping']"
    )

    CAR_NAME_LOCATOR = (By.CLASS_NAME, "drive-preview-title")

    BIKE_TEXT_LOCATOR = (By.CSS_SELECTOR, ".results-text .text")

    DURATION_TEXT_LOCATOR = (By.CSS_SELECTOR, ".results-text .duration")

    LOGO_LOCATOR = (By.CLASS_NAME, "logo-image")
    TO_LABEL_LOCATOR =(
        By.XPATH,
        "//input[@id='to']/following-sibling::label")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def _find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def _click(self, locator):
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        element.click()

    def _enter_text(self, locator, text):
        element = self._find_element(locator)
        element.clear()
        element.send_keys(text)

    def _get_text(self, locator):
        element = self._find_element(locator)
        if element.tag_name in ("input", "textarea"):
            return element.get_attribute("value") or ""
        return element.text

    def _clear_text(self, locator):
        self._find_element(locator).clear()

    def enter_from_location(self, address):
        self._enter_text(self.FROM_LOCATOR, address)

    def enter_to_location(self, address):
        self._enter_text(self.TO_LOCATOR, address)

    def clear_from_location(self):
        self._clear_text(self.FROM_LOCATOR)

    def clear_to_location(self):
        self._clear_text(self.TO_LOCATOR)

    def get_from_location(self):
        return self._get_text(self.FROM_LOCATOR)

    def get_to_location(self):
        return self._get_text(self.TO_LOCATOR)

    def click_personal_option(self):
        self._click(self.PERSONAL_OPTION_LOCATOR)

    def get_personal_option_text(self):
        return self._get_text(self.PERSONAL_OPTION_LOCATOR)

    def click_comfort_card(self):
        self._click(self.COMFORT_LOCATOR)


    def get_selected_fare_card_text(self):
        return self._get_text(self.SELECTED_FARE_CARD)

    def click_taxi_button(self):
        self._click(self.TAXI_BUTTON)

    def click_add_telephone_button(self):
        self._click(self.ADD_TELEPHONE_BUTTON)

    def enter_phone_number(self, phone_number):
        self._enter_text(self.ENTER_PHONE_NUMBER_FIELD, phone_number)

    def clear_phone_number(self):
        self._clear_text(self.ENTER_PHONE_NUMBER_FIELD)

    def get_phone_number(self):
        return self._get_text(self.ENTER_PHONE_NUMBER_FIELD)

    def click_next_phone_number_button(self):
        self._click(self.NEXT_PHONE_NUMBER_FIELD)

    def enter_sms_code(self, code):
        self._enter_text(self.SMS_CODE_FIELD, code)

    def clear_sms_code(self):
        self._clear_text(self.SMS_CODE_FIELD)

    def get_sms_code(self):
        return self._get_text(self.SMS_CODE_FIELD)

    def click_confirm_phone_button(self):
        self._click(self.CONFIRM_PHONE_BUTTON)

    def get_saved_phone_number(self):
        return self._get_text(self.SAVED_PHONE_NUMBER_LOCATOR)

    def click_add_payment_button(self):
        self._click(self.ADD_PAYMENT_BUTTON)

    def click_add_card_button(self):
        self._click(self.ADD_CARD_BUTTON)

    def enter_card_number(self, card_number):
        self._enter_text(self.CARD_NUMBER_FIELD, card_number)

    def clear_card_number(self):
        self._clear_text(self.CARD_NUMBER_FIELD)

    def get_card_number(self):
        return self._get_text(self.CARD_NUMBER_FIELD)

    def enter_card_code(self, card_code):
        self._enter_text(self.CARD_CODE_FIELD, card_code)

    def clear_card_code(self):
        self._clear_text(self.CARD_CODE_FIELD)

    def get_card_code(self):
        return self._get_text(self.CARD_CODE_FIELD)

    def click_confirm_add_card_button(self):
        self._click(self.CONFIRM_ADD_CARD_BUTTON)

    def click_close_card_modal_button(self):
        self._click(self.CLOSE_CARD_MODAL_BUTTON)

    def get_saved_payment_type(self):
        return self._get_text(self.SAVED_PAYMENT_TYPE_LOCATOR)

    def enter_comment(self, comment):
        self._enter_text(self.COMMENT_FIELD, comment)

    def clear_comment(self):
        self._clear_text(self.COMMENT_FIELD)

    def get_comment(self):
        return self._get_text(self.COMMENT_FIELD)

    def click_blanket_button(self):
        self._click(self.BLANKET_BUTTON)

    def get_blanket_switch_state(self):
        switch = self._find_element(self.BLANKET_SWITCH_STATE)
        checked = switch.get_property("checked")
        if checked is not None:
            return checked

    def click_ice_cream_plus_button(self):
        self._click(self.ICE_CREAM_PLUS_BUTTON)

    def get_ice_cream_count(self):
        return self._get_text(self.ICE_CREAM_COUNT)

    def click_order_taxi_button(self):
        self._click(self.ORDER_TAXI_BUTTON)

    def is_car_search_modal_visible(self):
        return self._find_element(self.CAR_SEARCH_MODAL).is_displayed()

    def get_car_search_modal_text(self):
        return self._get_text(self.CAR_SEARCH_MODAL)

    def click_drive_icon(self):
        self._click(self.DRIVE_ICON_LOCATOR)

    def click_bike_icon(self):
        self._click(self.BIKE_ICON_LOCATOR)

    def click_book_button(self):
        self._click(self.BOOK_BUTTON_LOCATOR)

    def click_camping(self):
        self._click(self.CAMPING_LOCATOR)

    def get_camping_text(self):
        return self._get_text(self.CAMPING_LOCATOR)

    def get_car_name(self):
        return self._get_text(self.CAR_NAME_LOCATOR)

    def get_bike_text(self):
        return self._get_text(self.BIKE_TEXT_LOCATOR)

    def get_duration_text(self):
        return self._get_text(self.DURATION_TEXT_LOCATOR)

    def get_logo_alt(self):
        return self._find_element(self.LOGO_LOCATOR).get_attribute("alt") or ""

    def get_to_label_text(self):
        return self._get_text(self.TO_LABEL_LOCATOR)

    def get_to_label_for(self):
        return self._find_element(self.TO_LABEL_LOCATOR).get_attribute("for")


    # 9.4.2: añade aquí get_logo_alt() y get_to_label_for()
    def enter_locations(self, from_address, to_address):
        self.enter_from_location(from_address)
        self.enter_to_location(to_address)

    # 9.4.3: añade aquí enter_locations() y completa choose_camping_car()
    def choose_camping_car(self, from_address, to_address):
        # Call the existing page methods here
        self.enter_from_location(from_address)
        self.enter_to_location(to_address)
        self.click_personal_option()
        self.click_drive_icon()
        self.click_book_button()
        self.click_camping()
        pass
