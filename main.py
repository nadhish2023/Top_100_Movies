from bs4 import BeautifulSoup
import requests

response=requests.get("https://editorial.rottentomatoes.com/guide/best-movies-21st-century/")

contents=BeautifulSoup(response.text,"html.parser")

contents=contents.find_all(name="div",class_="article_movie_title")

i=1
for content in contents:
    title=content.find(name="h2").find(name="a").getText()
    link=content.find(name="h2").find(name="a").get("href")
    year=content.find(name="h2").find(name="span").getText()
    if not title: continue
    print(i,"-",title,year)
    print(link)
    i+=1
    print()