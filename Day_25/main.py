import pandas as pd 
import numpy as np

nums = [1, 2, 3, 4, 5]

s = pd.Series(nums)
# print(s)

# or

s_i = pd.Series(nums, index=[1,3,6,8,10])
                

# print(s_i)

# creating pandas series from a dict 

dict_das = {
    "Name" : "Akeeb Abubakr Busayo",
    "Age": 20,
    "State of origin": "Osun State",
    "Language": "Yoruba"
}

dict_series = pd.Series(dict_das)

# print(dict_series)

# data = [["Abubakr", "Ilorin" "Kwara", "Nigeria", "Yoruba"], ['Moridayyah', "Ibadan", "Oyo", "Nigera", "Yoruba"], ["Qoreeb", "Abuja", "FCT", "Nigeria", "English"], ["Busayo", "Dallas", "Texas", "US", "English"]]

# strct_data = pd.DataFrame(data, columns=['Name', "City", "State", "Country", "Language"])

# print(strct_data)

# for dict

# data = [
#     {'Name': 'Asabeneh', 'Country': 'Finland', 'City': 'Helsinki'},
#     {'Name': 'David', 'Country': 'UK', 'City': 'London'},
#     {'Name': 'John', 'Country': 'Sweden', 'City': 'Stockholm'}]


# res = pd.DataFrame(data)

# print(res)

csv_data = pd.read_csv('people.csv')
# print(df)

# print(csv_data.head(19))

# print(csv_data.tail(20))

shape = csv_data.shape
# print(shape)
column = csv_data.columns
# print(column)

name = csv_data['name']
# print(name)
description = csv_data.describe()

csv_data['name'] = 'Name'

# print(description)
# print(csv_data)

csv_data['monthly_income'] = csv_data['monthly_income'] + 50

# print(csv_data)
birth_years = [2000, 1995, 1998, 2002, 1991, 2004, 1997, 1993, 1986, 1999, 1988, 2001, 1994, 2005, 1990, 1996, 1992, 2003, 1985, 1998, 1981, 2000, 1989, 1997, 1993, 2002, 1995, 1987, 2004, 1999, 1991, 1996, 1984, 2000, 1988, 2001, 1992, 1998, 1994, 2003, 1990, 1997, 1982, 2005, 1999, 1987, 1995, 2002, 1989, 1996]

csv_data['Birth_Year'] = birth_years
# print(csv_data)
