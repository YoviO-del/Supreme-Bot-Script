from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

#open website and wait 3 seconds

wd = webdriver.Chrome()
wd.get("https://us.supreme.com/products/e4d-8xysqvamo37w")
time.sleep(3)

try:
    option = Select(wd.find_element(By.XPATH, '//*[@id="MainContent"]/div/div/div[2]/section/div[1]/div/select'))

    option.select_by_visible_text("Large")

    add_button = WebDriverWait(wd, 10).until(
        EC.presence_of_element_located((By.XPATH, '//*[@id="MainContent"]/div/div/div[2]/section/div[1]/button'))
    )

    wd.execute_script("arguments[0].click();", add_button)
    time.sleep(3)

    buy_button = WebDriverWait(wd, 10).until(
        EC.presence_of_element_located((By.XPATH, '//*[@id="MainContent"]/div[1]/div[1]/div[2]/a[2]/span'))
    )
    wd.execute_script("arguments[0].click();", buy_button)
    time.sleep(3)

    email = WebDriverWait(wd, 10).until(
        EC.presence_of_element_located((By.XPATH, '//*[@id="email"]'))
    )
    email.send_keys("JohnDoe@gmail.com")
    time.sleep(1)


    first_name = WebDriverWait(wd, 10).until(
        EC.presence_of_element_located((By.XPATH, '//*[@id="TextField0"]'))
    )
    first_name.send_keys("John")
    time.sleep(1)

    last_name = WebDriverWait(wd, 10).until(
        EC.presence_of_element_located((By.XPATH, '//*[@id="TextField1"]'))
    )
    last_name.send_keys("Doe")

    time.sleep(1)

    address = WebDriverWait(wd, 10).until(
        EC.presence_of_element_located((By.XPATH, '//*[@id="shipping-address1"]'))
    )
    address.send_keys("123 random street")

    time.sleep(1)

    city = WebDriverWait(wd, 10).until(
        EC.presence_of_element_located((By.XPATH, '//*[@id="TextField3"]'))
    )
    city.send_keys("Leesburg")

    time.sleep(1)

    phone_number = WebDriverWait(wd, 10).until(
        EC.presence_of_element_located((By.XPATH, '//*[@id="TextField5"]'))
    )
    phone_number.send_keys("3478749800")

    time.sleep(1)

    postal_code = WebDriverWait(wd, 10).until(
        EC.presence_of_element_located((By.XPATH, '//*[@id="TextField4"]'))
    )
    postal_code.send_keys("20000")

    time.sleep(1)

    def switch_to_iframe_by_partial_id(partial_id):
        """
        Locates an iframe by a partial match in its 'id' attribute
        and switches the WebDriver's context to it.
        """
        try:
            # Use an XPath to find an iframe whose ID contains the partial_id
            iframe_element = wd.find_element(
                By.XPATH, f"//iframe[contains(@id, '{partial_id}')]"
            )
            # Switch the WebDriver's focus to that iframe
            wd.switch_to.frame(iframe_element)
            return True
        except Exception:
            # If the iframe isn't found, log or pass, then return False
            return False

    def enter_card_info():
        """Enter credit card details into the payment form inside iframes"""

        # 1 Enter Card Number
        if switch_to_iframe_by_partial_id("card-fields-number"):
            card_input = WebDriverWait(wd, 10).until(
                EC.element_to_be_clickable((By.ID, "number"))
            )
            card_input.send_keys("4242424242424242")
            wd.switch_to.default_content()

        # 2 Enter Expiry Date
        if switch_to_iframe_by_partial_id("card-fields-expiry"):
            expiry_input = WebDriverWait(wd, 10).until(
                EC.element_to_be_clickable((By.ID, "expiry"))
            )
            expiry_input.send_keys("12")
            time.sleep(0.2)  # Add a slight delay (200ms)
            expiry_input.send_keys("26")
            wd.switch_to.default_content()

        # 3 Enter CVV
        if switch_to_iframe_by_partial_id("card-fields-verification_value"):
            cvv_input = WebDriverWait(wd, 10).until(
                EC.element_to_be_clickable((By.ID, "verification_value"))
            )
            cvv_input.send_keys("222")
            wd.switch_to.default_content()

        # 4 Enter Cardholder Name (if needed)
        if switch_to_iframe_by_partial_id("card-fields-name"):
            name_input = WebDriverWait(wd, 10).until(
                EC.element_to_be_clickable((By.ID, "name"))
            )
            name_input.send_keys("john smith")
            wd.switch_to.default_content()

    enter_card_info()
    time.sleep(0.5)

    process_payment = WebDriverWait(wd, 10).until(
        EC.presence_of_element_located((By.XPATH, '//*[@id="checkout-pay-button"]'))
    )

    wd.execute_script("arguments[0].click();", process_payment)
    time.sleep(3)


except Exception as e:
    print(f"Error: {e}")
