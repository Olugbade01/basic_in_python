import pandas as pd 
# import numpy as np
import json
# import openpyxl
import tabulate

# 1.1
hacker_data = pd.read_csv('hacker_news.csv')
# print(hacker_data)
# # hacker_data = hacker_data.head(10)
# # hacker_data.to_html('hack.html', index=False)
    
    
# 1.2

# print(hacker_data.head(5))

# # 1.3
# print(hacker_data.tail(5))

# 1.4

# print(hacker_data.title)

# 1.5
# print(hacker_data.shape)

# 1.5.1
titles = hacker_data['title']

# python_titles = titles[titles.str.contains('python')]

# print(python_titles)
javaScript_titles = titles[titles.str.contains('JavaScript')]
print(javaScript_titles)