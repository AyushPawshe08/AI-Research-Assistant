from tools.scrapper_tool import scrape_website

url = "https://www.skysports.com/football/news"

result = scrape_website(url)

print(result[:1000])