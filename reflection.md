### what copilot generated

two functions done by github copilot: def load_data and def clean_column_names

1.  **load_data**: i just typed the function and the initial comment. copilot added the pd.read_csv line and the try, except block for error handling
2.  **clean_column_names**: after typing the function name and a comment describing the goal, copilot suggested the logic to chain .str.lower() and .str.replace(' ', '\_')

### what i modified

load*data: i changed copilot’s code to be sure the except code targeted filenotfounderror and printed a simple path error by using an f-string
clean_column_names: i added the extra .str.replace('[^a-z0-9*]', '', regex=true) step. I did it to remove any weird characters from the column headers that copilots output missed
