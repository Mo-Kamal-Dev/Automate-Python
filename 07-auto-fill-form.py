from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service


def auto_fill_form(url, fields):
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)

    print(f"Opening: {url}")
    driver.get(url)

    for field_id, value in fields.items():
        try:
            element = driver.find_element(By.ID, field_id)
            element.clear()
            element.send_keys(value)
            print(f"✓ Filled field '{field_id}' with: {value}")
        except Exception as e:
            print(f"✕ Could not find field '{field_id}':{e}")
    
    input("\nForm filled! Press Enter to close the browser...")
    driver.quit()

if __name__ == "__main__":

    auto_fill_form(
        url="https://the-internet.herokuapp.com/login",
        fields= {
            "username":"tomsmith",
            "password":"SuperSecretPassword!",
        },
    )