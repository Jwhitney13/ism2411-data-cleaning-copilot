# Reflection on Data Cleaning Project

## 1. What Copilot generated
I used GitHub Copilot to help me create functions in “data_cleaning.py”, like “clean_column_names()” and “remove_invalid_rows()”.
I used Copilot by writing comments describing what each function should do. Copilot suggested the function code, which I then reviewed.

## 2. What I modified
I changed variable names to be more readable, ensured all strings were working and capitalized consistently, and converted the “price” and “qty” columns to numbers.  
I also added checks to remove negative values because Copilot’s suggestion didn’t handle that fully.

## 3. What I learned
I learned that Copilot is useful for quickly generating code structure, but you still need to understand the logic to make it work correctly. It is definitely difficult to learn but it is a very useful tool to have.
For example, Copilot suggested filtering prices, but I had to fix the type conversion so the comparison would not fail.  
I also practiced how to clean messy datasets with pandas and learned the importance of commenting each step for clarity.