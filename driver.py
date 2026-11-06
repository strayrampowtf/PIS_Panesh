class Driver:
    def __init__(self, last_name, first_name, patronymic, experience_years):
        self.__last_name = last_name
        self.__first_name = first_name
        self.__patronymic = patronymic
        self.__experience_years = experience_years

    @property
    def last_name(self):
        return self.__last_name

    @property
    def first_name(self):
        return self.__first_name

    @property
    def patronymic(self):
        return self.__patronymic

    @property
    def experience_years(self):
        return self.__experience_years