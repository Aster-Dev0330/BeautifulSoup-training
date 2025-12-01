import requests
from bs4 import BeautifulSoup

def main():
    res = requests.get("https://www.orangepage.net/recipes/ingredients/%E9%87%8E%E8%8F%9C/%E6%A0%B9%E8%8F%9C/%E3%81%AB%E3%82%93%E3%81%98%E3%82%93")
    soup = BeautifulSoup(res.text, "html.parser")


    p_tit_tags = soup.find_all("p", class_="font-medium leading-[1.5] text-title mb-2 line-clamp-2 max-md:line-clamp-3 max-md:text-xs")
    p_tit_str = [x.string for x in p_tit_tags]
    
    print(p_tit_str)

if __name__ == "__main__":
    main()
