import requests
from bs4 import BeautifulSoup
import time
import json
from urllib.parse import urljoin,urlparse
from urllib.robotparser import RobotFileParser


def can_fetch(url, user_agent="*"):
    parsed=urlparse(url)
    robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"
    rp=RobotFileParser()
    rp.set_url(robots_url)
    try:
        rp.read()
        return rp.can_fetch(user_agent, url)
    except Exception:
        print("Warning: robots.txt not accessible, proceeding cautiously.")
        return True


def fetch_data(url,delay=1):
    if not can_fetch(url):
        print(f"Blocked by robots.txt: {url}")
        return []

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        time.sleep(delay)  

        soup=BeautifulSoup(response.content, "html.parser")
        headlines=soup.find_all("span", {"class": "container__headline-text"})
        return headlines

    except requests.RequestException as e:
        print(f"Network error fetching {url}: {e}")
        return []
    
def convert_to_dict(data, base_url, keyword=None):
    dictionary_data = []

    for row in data:
        title=row.get_text(strip=True)

        if keyword and keyword.lower() not in title.lower():
            continue

        a_tag=row.find_parent("a")
        if not a_tag or not a_tag.get("href"):
            continue

        url=urljoin(base_url, a_tag["href"])

        time_tag=row.find_parent("li")
        published=None
        if time_tag:
            t=time_tag.find("time")
            if t and t.has_attr("datetime"):
                published=t["datetime"]

        dictionary_data.append({
            'title': title,
            'url': url,
            'time': published
        })

    return dictionary_data


def save_json(data, output_file):
    with open(output_file,"w",encoding="utf-8") as f:
        json.dump(data,f,indent=2,ensure_ascii=False)
    print(f"Saved {len(data)} headlines to {output_file}")
    

def main():
    url="https://edition.cnn.com"
    output_file="output.json"
    
    keyword=input("Enter a keyword to filter headlines (press Enter to skip): ").strip()
    if not keyword:
        keyword = None

    delay=1

    print("Fetching headlines...")
    
    raw_data=fetch_data(url,delay)
    dictionary_data=convert_to_dict(raw_data,url,keyword)
    save_json(dictionary_data,output_file)




if __name__=="__main__":
    main()
