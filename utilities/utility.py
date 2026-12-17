from openpyxl import load_workbook
import os

class Utility:

    @staticmethod
    def read_login_data():

        file_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "TestData.xlsx"
        )

        workbook = load_workbook(file_path)
        sheet = workbook.active

        user_id = sheet["B1"].value
        password = sheet["B2"].value

        workbook.close()

        return user_id, password