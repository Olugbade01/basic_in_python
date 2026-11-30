import pandas as pd 
# import numpy as np
import json
# import openpyxl
import tabulate

# 1.1
hacker_data = pd.read_csv('hacker_news.csv')
# print(hacker_data)
hacker_data = hacker_data.head(10)
hacker_data.to_html('hack.html', index=False)
    
    
# 1.2

# print(hacker_data.head(5))

# # 1.3
# print(hacker_data.tail(5))

# 1.4


