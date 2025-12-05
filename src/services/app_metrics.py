from bs4 import BeautifulSoup
import requests



class RatingExtractor:
    def __init__(self):
        #url="https://apps.apple.com/jp/app/instagram/id389801252#productRatings"
        pass  # load anything needed (model, API keys, etc.)

    def extract(self, url: str):
        # call your existing rating scraping/parser logic here
        rating_data = App_rating(url)
        return rating_data
    


def App_rating(url):
    obj=requests.get(url)
    soup = BeautifulSoup(obj.text,'html.parser')
    rating=soup.find_all(["script"])[1]

    rating_list=rating.text.split("aggregateRating")[1].split(",")

    return rating_list

