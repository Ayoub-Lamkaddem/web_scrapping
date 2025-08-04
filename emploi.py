import requests
from bs4 import BeautifulSoup
import csv
from dotenv import load_dotenv
import os

def scrapData():
    input_date = input("Please enter a Date in following format MM/DD/YYYY: ")

    load_dotenv()
    raw_path = os.getenv("DATA_URL")
    page = requests.get(raw_path.format(INPUT_DATE=input_date))
    src = page.content
    soup = BeautifulSoup(src, "lxml")
    matches_details = []
    
    championships = soup.find_all("div", {"class":"matchCard"})
    
    def get_match_info(championships):
        championship_title = championships.contents[1].find("h2").text.strip()
        all_matches = championships.contents[3].find_all("div", {"class":"item"})
        '''all_matches = championships.contents[3].find_all(
        "div",
        class_=["item future liItem", "item now liItem"]
        )'''
        number_of_matches = len(all_matches)

        for i in range(number_of_matches):
            #get teams names
            teamsA = all_matches[i].find('div', {'class':'teamA'}).text.strip()
            teamsB = all_matches[i].find('div', {'class':'teamB'}).text.strip()
            
            #get Score
            score_matches = all_matches[i].find('div',{'class':'MResult'}).find_all('span',{'class':'score'})
            score = f"{score_matches[0].text.strip()} - {score_matches[1].text.strip()}"

            #get match time
            match_time = all_matches[i].find('div',{'class':'MResult'}).find('span',{'class':'time'}).text.strip()

            #add match info to matches_details
            matches_details.append({'BOTOLA OF':championship_title,
                                    'premier equipe':teamsA,
                                    '2eme equipe':teamsB,
                                    'time':match_time,
                                    'score':score
                                    })

    for i in range(len(championships)):
        get_match_info(championships[i])

    print(matches_details)
    keys = matches_details[0].keys()

    with open('matches-details.csv', 'a', encoding='utf-8-sig', newline='') as output_file:
        dict_writer = csv.DictWriter(output_file, keys, delimiter=';')
        if os.path.getsize("matches-details.csv") == 0:
            print("EMPTY CSV")
            dict_writer.writeheader()
        dict_writer.writerows(matches_details)
        print("file created")

scrapData()
