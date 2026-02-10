from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import json

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 5)
driver.get('http://www.scrapethissite.com/pages/ajax-javascript/')


years = ["2010", "2011", "2012", "2013", "2014", "2015"]

films = []

for year in years:
    select_year = driver.find_element(By.XPATH, f'//*[@id="{year}"]').click()
    table = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "table")))
    
    
    table_films = driver.find_elements(By.CLASS_NAME, 'film')
    
    for film in table_films:
        title = film.find_element(By.CLASS_NAME, 'film-title').text
        nominations = film.find_element(By.CLASS_NAME, 'film-nominations').text
        wins = film.find_element(By.CLASS_NAME, 'film-awards').text
        
        
        films.append(
            {
                "year": year,
                "title": title,
                "nominations": nominations,
                "wins" : wins
            }
        )
    
with open("films.json", "w", encoding="utf-8") as file:
    json.dump(films, file, ensure_ascii=False, indent=4)

    
driver.quit()