import os

from bs4 import BeautifulSoup
import requests
import smtplib
from dotenv import load_dotenv


amazon_url = "https://appbrewery.github.io/instant_pot"

load_dotenv()

my_email = os.getenv("my_email")
password = os.getenv("password")
to_email = os.getenv("to_email")

headers = {
    "Accept-Language":"en",
    "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36 OPR/123.0.0.0"
}

response = requests.get(amazon_url,headers=headers)
amazon_web_page = response.text

soup = BeautifulSoup(amazon_web_page,"html.parser")
price_tag_whole = soup.find(name="span",class_="a-price-whole")
price_tag_fraction = soup.find(name="span",class_="a-price-fraction")

whole_price = float(f"{price_tag_whole.getText()}{price_tag_fraction.getText()}")
print(whole_price)

title_tag = soup.find(name="span",class_="a-size-large product-title-word-break")
title = title_tag.getText()

message =f"Subject:Amazon Price Tracker\n\nTitle: {title}t\nLink: {amazon_url}\nPrice: {whole_price}"

if whole_price < 100.0:
    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=my_email,password=password)
        connection.sendmail(from_addr=my_email,
                            to_addrs=to_email,
                            msg=message.encode("utf-8"))


