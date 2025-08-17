# import pandas as pd
# my_dict = {
#     "name": ["Alice"],
#     "age": [25],
#     "city": ["Delhi"]
# }
# d=pd.DataFrame(my_dict)
# print(d)


# import pandas as pd
# df=pd.read_csv("money.csv")
# print(df)


# import pandas as pd
# dict={
#     "name":["Jayant","Goldie","Ajay","Nishant","Ram"],
#     "age":[16,30,21,21,19],
#     "city":["gwalior","Bhind","Morena","Datiya","Ujjan"]
# }
# d=pd.DataFrame(dict)
# print(d)


# import pandas as pd
# l1=["jayant","nishant","ajay"]
# d=pd.Series(l1)
# print(d)  


#--------------------index se value nikalna-----------------------
# import pandas as pd
# l1=["jayant","nishant","ajay"]
# print(l1[1])
 

#-------------------index dena--------------------------------
# import pandas as pd
# l1=["jayant","nishant","ajay"]
# myvar = pd.Series(l1, index = ["x", "y", "z"])
# print(myvar)
# print(myvar["x"])

#------------------to make series----------------------
# import pandas as pd
# calories = {"day1": 420, "day2": 380, "day3": 390}
# myvar = pd.Series(calories)
# print(myvar)


#-------------------------index se value nikalna------------------------
# import pandas as pd
# calories = {"day1": 420, "day2": 380, "day3": 390}
# myvar = pd.Series(calories, index = ["day1", "day2"])
# print(myvar)


#---------------------------------to find how much rows--------------------------------
# import pandas as pd
# pd.options.display.max_rows=2
# df=pd.read_csv("money.csv")
# print(df)


#-----------------------------save dataframe to csv---------------------
# import pandas as pd
# dict={
#     "name":["Jayant","Goldie","Ajay","Nishant","Ram"],
#     "age":[16,30,21,21,19],
#     "city":["gwalior","Bhind","Morena","Datiya","Ujjan"]
# }
# df=pd.DataFrame(dict)
# df.to_csv("dict.csv")
# print(df)



#-------------------------------------------------------------------------------Viewing and inspecting data--------------------------------------------------------------------------------------

#------------------------------returns the first n rows-----------------------------------
# import pandas as pd
# d=pd.read_csv("money.csv")
# df=d.head(5)
# print(df)


#---------------------------------niche ke panch dedega-----------------------------------
# import pandas as pd
# d=pd.read_csv("money.csv")
# df=d.tail(5)
# print(df)


#-----------------------------------returns tuple (rows , columns)------------------------------
# import pandas as pd
# d=pd.read_csv("money.csv")
# df=d.shape
# print(df)


#------------------------------------give info----------------------------------------------
# import pandas as pd
# d=pd.read_csv("money.csv")
# df=d.info()
# print(df)


#----------------------------------tells Summary statistics for numerical columns.-----------------------------
# import pandas as pd
# d=pd.read_csv("money.csv")
# df=d.describe()
# print(df)


#---------------------------------Displays column data types-----------------------------------
import pandas as pd
d=pd.read_csv("money.csv")
df=d.dtypes()
print(df)