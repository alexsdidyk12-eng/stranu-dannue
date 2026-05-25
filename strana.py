import requests
from bs4 import BeautifulSoup

URL="https://www.scrapethissite.com/pages/simple/"
response=requests.get(URL)


#print(response.status_code)
#print(response.text)

soup=BeautifulSoup(response.text, "html.parser")

#print(soup.title.text)

countries=soup.find_all("div",class_="country")
#print(len(countries))

#print(countries)

onecountry=countries[0]

#print(onecountry)

capital =onecountry.find("span", class_="country-capital").get_text()
#print(capital)
population=onecountry.find("span", class_="country-population").get_text()
#print(population)
area=onecountry.find("span", class_="country-area").get_text()
#print(area)
for country in countries:
    countryName=country.find("h3",class_="country-name").get_text(strip=True)
    capital=country.find("span", class_="country-capital").get_text(strip=True)
    population=country.find("span", class_="country-population").get_text(strip=True)
    area=country.find("span", class_="country-area").get_text(strip=True)
    print("Country: " + countryName + " Capital: " + capital + " Popul: " + population + " Area: " + area)