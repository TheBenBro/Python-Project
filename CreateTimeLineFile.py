from datetime import datetime
class CreateTimeLine():
    def __init__(self):
        pass
        
    def AddText(self, new_text):
        temp_date = datetime.now().strftime("%Y-%m-%d")

        with open("demofile.txt", "a") as f:
            if self.find_text("demofile.txt", temp_date) == False:
                f.write("\n" + temp_date + "\n"+ "- " + new_text + "\n")
            else:
                f.write("- " + new_text + "\n")

        #self.text += new_text + "\n"
        
    def find_text(self, filepath, search_string):
        try:
            with open(filepath, 'r') as f:
                content = f.read()
                if search_string in content:
                    print(f"Found '{search_string}' in the file.")
                    return True
                else:
                    print(f"'{search_string}' not found in the file.")
                    return False
        except FileNotFoundError:
            print(f"Error: File '{filepath}' not found.")