import requests
import pandas as pd
from bs4 import BeautifulSoup

response=requests.get("https://www.amazon.in/s/ref=mega_elec_s23_1_2_1_4?rh=i%3Aelectronics%2Cn%3A4363159031&ie=UTF8&bbn=976419031")
print(response)
                                                  