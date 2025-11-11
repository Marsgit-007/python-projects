import re
import pandas as pd
from selenium import webdriver
from msedge.selenium_tools import EdgeOptions
from msedge.selenium_tools import Edge
import requests
from bs4 import BeautifulSoup


def superslice(string):
    string = string.lower()
    string = re.sub("\s\s+", " ", string)
    if "employees and directors" in string:
        string = string.replace("employees and directors", "")
    else:
        pass
    if "the average number of employees during the year was" in string:
        string = string.replace(
            "the average number of employees during the year was", ""
        )
    else:
        pass
    if "nil" in string:
        string = "nil"
    else:
        pass
    if "average number of employees during the period" in string:
        string = string.replace("average number of employees during the period", "")
    else:
        pass
    if "intangible" in string:
        string = string.replace("intangible", "")
    else:
        pass
    return string




remove_list = [
    "employees and directors",
    "the average number of employees during the year was",
    "average number of employees during the period",
    "intangible",
    "the average number of persons employed by the company (including the director)",
    "number average number of persons employed by the company",
    "tangible",
    "employees during the period",
    "the average number of employees",
    "page",
    "employees average number of employees, including directors, during the year was",
    "employees during the period the average number of employees",
    "employees the average monthly number of persons (including directors) employed by the company during the year",
    "employees the average monthly number of persons (including directors) employed by the company",
    "employees render the related service, the liability is measured on a discounted present value basis. the unwinding of the discount is",
    ",",
    "staff numbers the average number of persons employed by the company (including directors) during the year",
]


def after_brackets(text):
    text = str(text)
    where_ellipsis = text.rfind(")")
    if where_ellipsis == -1:
        return text
    return text[: where_ellipsis + 1]


def slice_with_list(string):
    string = str(string)
    string = string.lower()
    string = re.sub("\s\s+", " ", string)
    for unwanted in remove_list:
        if unwanted in string:
            string = string.replace(unwanted, "")
        else:
            pass

    return after_brackets(string)



progress_list = []

headers = {
    "pragma": "no-cache",
    "cache-control": "no-cache",
    "dnt": "1",
    "upgrade-insecure-requests": "1",
    "user-agent": "Mozilla/5.0 (X11; CrOS x86_64 8172.45.0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/51.0.2704.64 Safari/537.36",
    "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9",
    "accept-language": "en-GB,en-US;q=0.9,en;q=0.8",
}

df = pd.read_excel("IT_List_Full_Mars.xlsx")

final_list = []

codes = df["CompanyNum"]

opt = EdgeOptions()
opt.use_chromium = True
opt.add_argument("headless")
opt.add_argument("disable-gpu")
driver = Edge(options=opt)

for number in codes:
    progress_list.append(number)
    try:
        final_dict = {}
        if len(str(number)) == 7:
            driver.get(
                "https://find-and-update.company-information.service.gov.uk/company/0%s/filing-history/"
                % (number)
            )
        else:
            driver.get(
                "https://find-and-update.company-information.service.gov.uk/company/%s/filing-history/"
                % (number)
            )

        account_box = driver.find_element_by_id("filter-category-accounts")
        account_box.click()
        try:
            ixbrl = driver.find_element_by_xpath(
                "/html/body/div[1]/main/div[4]/div[4]/table/tbody/tr[2]/td[4]/div[2]/a"
            )
            url = ixbrl.get_attribute("href")
            url = url.replace("download=1", "download=0")
            r = requests.get(
                url,
                headers={
                    "User-agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:61.0) Gecko/20100101 Firefox/61.0"
                },
            )

            c = r.content
            c = c.lower()
            soup = BeautifulSoup(c, "html.parser")
            a = soup.get_text().replace("\n", " ")
            if "employees" in a:
                amount = a[
                    a.find("employees") : a.find("employees") + len("employees") + 125
                ]
                test = slice_with_list(str(amount))
                if test.replace(" ", "") == "":
                    final_dict["Employee amount"] = "Please check Ixbrl online"
                else:
                    final_dict["Employee amount"] = slice_with_list(str(amount))
            elif "employed" in a:
                amount = a[a.find("staff") : a.find("staff") + len("staff") + 125]
                test = slice_with_list(str(amount))
                if test.replace(" ", "") == "":
                    final_dict["Employee amount"] = "Please check Ixbrl online"
                else:
                    final_dict["Employee amount"] = slice_with_list(str(amount))
            else:
                final_dict["Employee amount"] = "STAFF NUMBER NOT AVAILABLE IN FILE"

        except Exception as err:
            final_dict["Employee amount"] = "IXBRL NOT AVAILABLE"
            print(err)

        if len(str(number)) == 7:
            url = (
                "https://find-and-update.company-information.service.gov.uk/company/0%s/officers"
                % (number)
            )
        else:
            url = (
                "https://find-and-update.company-information.service.gov.uk/company/%s/officers"
                % (number)
            )

        r = requests.get(
            url,
            headers={
                "User-agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:61.0) Gecko/20100101 Firefox/61.0"
            },
        )
        c = r.content
        c = c.lower()
        soup = BeautifulSoup(c, "html.parser")
        all = soup.find_all("div", {"class": "entire-wrapper"})
        all = soup.find_all("main", {"class": "search"})
        all = soup.find("div", {"id": "content-container"})
        all = (
            all.find("h2", {"id": "company-appointments"})
            .text.replace("\n", "")
            .replace(" ", "")
        )
        sentence = all
        s = [int(s) for s in re.findall(r"-?\d+\.?\d*", sentence)]
        realdata = s[0] - s[1]
        final_dict["Officer number"] = str(realdata)
        final_dict["Company code"] = str(number)
        final_list.append(final_dict)
    except:
        final_dict["Employee amount"] = "error occured"
        final_dict["Officer number"] = "error occured"
        final_dict["Company code"] = str(number)
        final_list.append(final_dict)
        print(progress_list)

final_df = pd.DataFrame(final_list)
final_df.to_csv("stage_2.csv")