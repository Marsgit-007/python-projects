from selenium import webdriver

driver = webdriver.Firefox(executable_path="C:\\Marcelino\\firedriver\\geckodriver.exe")
driver.install_addon("C:\\Marcelino\\Python\\ublock_origin.xpi")

driver.get("https://kimcartoon.li/Cartoon/Bluey")

driver.find_element_by_class_name()
