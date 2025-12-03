from urllib.parse import urlparse,urljoin
import requests
import re


class RequestGuard:

    def __init__(self,url):
        url = urlparse(url)
        self.domain = url.netloc
        self.forbidden = self.parse_robots()

    def parse_robots(self):
        donotenter = []
        url = "https://" + self.domain + "/robots.txt"
        yoinked = requests.get(url)
        text = yoinked.text
        badlines = re.findall(r"Disallow:\s*(.*?)(?:\n|$)", text)
        for line in badlines:
            line = line.replace("Disallow:","")
            line = line.strip()
            donotenter.append(line)

        return donotenter


    def can_follow_link(self,url):
        initurl = url
        churl = urlparse(url)
        if churl.netloc != self.domain:
            return False
        chath = churl.path
        splath = chath.split("/")
        init = splath[1]
        init = "/" + init
        if init in self.forbidden:
            return False
        return True
    
    def make_get_request(self,url,use_stream = False):
        if not self.can_follow_link(url):
            return None
        return requests.get(url,stream=use_stream)

def writelines(ofile,content):
    with open(ofile,"w") as file:
        file.writelines(content)

def main():
    pass

if __name__ == "__main__":
    main()

