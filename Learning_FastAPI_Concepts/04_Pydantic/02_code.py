# def insert_patient_data(name, age):

#     print(name)
#     print(age)
#     print("Patient data inserted successfully!")

# insert_patient_data("John Doe", "thirty")  # This will not raise an error, but age is a string instead of an integer.

# Abhi yaha hamne data type ko khud validate kar rahe hai 
def insert_patient_data(name, age):

    if type(name) == str and type(age) == int:
        print(name)
        print(age)
        print("Patient data inserted successfully!")
    else:
        raise ValueError("Invalid data types. Name must be a string and age must be an integer.")

insert_patient_data("John Doe", 30)  # This will work fine.
insert_patient_data("Jane Smith", "twenty-five")  # This will raise a ValueError.