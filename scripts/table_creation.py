import pandas as pd
import re

data = pd.read_csv("./checkm_output/storage/bin_stats_ext.tsv", sep = "\t", header = None)

data1 = data

# pattern to recognize all different parts
pattern = r"'([^']+)':\s(?:'([^']*)'|(-?\d+(?:\.\d+)?)|\[(.*?)\])"
x = 0

# function to trasform the string in dictionaries
def parse_to_dict(l):
    l = l.lstrip("{").strip("}")
    matches = re.findall(pattern, l)  # Extract key-value pairs

    data_dict = {}
    for key, value, number, string in matches:
        if value:
            data_dict[key] = value
        elif number:
            if "." in number:
                data_dict[key] = float(number)
            else:
                data_dict[key] = int(number)
        elif string:
            data_dict[key] = string

    return data_dict

# creation of a big dataframe
d = list(data1[1].apply(parse_to_dict))
merge = pd.concat([data1[0], pd.DataFrame(d)], axis = 1)
merge.rename(columns={0: "MAG_id"}, inplace = True)

# merge.to_csv("./checkm_output/checkm_dataframe.csv", sep = "\t")

# Add a column for quality
merge.loc[(merge["Completeness"] < 50) | (merge["Contamination"] >= 5), "Quality"] = "Low"
merge.loc[(merge["Completeness"] >= 50) & (merge["Contamination"] < 5), "Quality"] = "Medium"
merge.loc[(merge["Completeness"] >= 90) & (merge["Contamination"] < 5), "Quality"] = "High"

merge.to_csv("./checkm_output/checkm_dataframe.csv", sep = "\t")

clean_data = merge[(merge["Quality"] == "Medium") | (merge["Quality"] == "High")]
display(clean_data)
