class LanguageSchool():
    def __init__(self,id,name,class_hour,class_duration):
        self.id = id
        self.name = name
        self.class_hour = class_hour
        self.class_duration = class_duration
        

    def class_details_info(self):
        print(f"ID              : {self.id}")
        print(f"Name            : {self.name}")
        print(f"Class Hour      : {self.class_hour}")
        print(f"Class Duration  : {self.class_duration}")

class student(LanguageSchool):
    def __init__(self, id, name, class_hour, class_duration,class_fees):
        super().__init__(id, name, class_hour, class_duration)
        self.class_fees = class_fees
        
    def class_details_info(self):
        print("\n----------Student Information details----------")
        super().class_details_info()
        print(f"Class fees      : {self.class_fees} MMK")
        print("-----------------------------------------")

class teacher(LanguageSchool):
    def __init__(self, id, name, class_hour, class_duration,degree):
        super().__init__(id, name, class_hour, class_duration)
        self.degree = degree
        
    def class_details_info(self):
        print("\n-----Class Teacher-----")
        super().class_details_info()
        print(f"Class Teacher's Degree : {self.degree}")
        print("-----------------------------------------")

if __name__ == "__main__":
    print("\n------------***Class Information***---------------")

    stu = student("STU0235","Thinzar","2hrs","3-Months",300000)
    teach = teacher("T00005","Alice","2hrs","3-Months","Phd(Korea)")

    stu.class_details_info()
    teach.class_details_info()

