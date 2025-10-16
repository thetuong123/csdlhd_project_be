from pymongo import MongoClient


myclient = MongoClient("mongodb://csdlhd:123123@13.215.47.62:27017")

database = myclient["tickets"]

collection = database["tickets"]

