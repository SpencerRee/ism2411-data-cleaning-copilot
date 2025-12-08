### what copilot generated

two functions done by github copilot: def load_data and def clean_column_names

1.  **load_data**: i just typed the function and the initial comment. copilot added the pd.read_csv line and the try, except block for error handling
2.  **clean_column_names**: after typing the function name and a comment describing the goal, copilot suggested the logic to chain .str.lower() and .str.replace(' ', '\_')

### what i modified

load*data: i changed copilot’s code to be sure the except code targeted filenotfounderror and printed a simple path error by using an f-string
clean_column_names: i added the extra .str.replace('[^a-z0-9*]', '', regex=true) step. I did it to remove any weird characters from the column headers that copilots output missed

### what i learned

i learned checking the data type is very important for cleaning. first i just tried to filter the negative prices, but the data still had text in the price column. i fixed it by adding `pd.to_numeric(..., errors='coerce')` first. converting the column to a number, turning the text into (missing data) to make the filtering way safer and easier.

for copilot, i learned it's great for starting pieces of code, but it doesn't really understand the data problems. the ai won't know if you have strings in your price column for example. i still have to check the data myself and fix its code to better handle the mess in the files.
