from utils.loader import load_data
from analyzer import forest_report

data = load_data("../data/trees.csv")

forest_report(data)