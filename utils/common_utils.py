import random

class CommonUtility:

    @staticmethod
    def get_custom_header():
        header = {"Content-Type": "application/json"}
        return header

    @staticmethod
    def get_unique_title(base_title: str):
        rand_num = random.randint(1000, 9999)
        return f"{base_title} - {rand_num}"
