from selenium import webdriver
# Using Chrome to access web
driver = webdriver.Edge()
# Open the website
driver.get("https://www.wikipedia.org/")

id_box = driver.find_element_by_id("searchInput")

id_box.send_keys("India")

search_button = driver.find_element_by_tag_name("button")

search_button.click()

ocean = driver.find_element_by_partial_link_text("Indian Ocean")

ocean.click()

GeneralOcean = driver.find_element_by_partial_link_text("Tropical Warm Pool")

GeneralOcean.click()
