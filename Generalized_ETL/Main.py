import csv
import random


try:
    dir=input("Enter your Dir: ")
except(FileNotFoundError):
    print("File Not Found")


Data_types=[]
Field_name=[]
Sample_data=[]
Validate=[]
lengths=[]
Matches_Assumed_Length=[]
Does_Not_Match_Assumed_Length = []
Checking_different_frequency=[]
checking_most_common_frequency=[]


def main():
    #Opening the users File To read the Field Names
    with open(dir,"r") as file:
        Reader=csv.DictReader(file)
        Field_names=Reader.fieldnames
        removed_whitespaces=[item for item in Field_names if item.strip()]
        print(removed_whitespaces)

    Len=len(removed_whitespaces)
    #Removing the Field Names Since We Dont need Field names in our Sample Data
    with open(dir,"r") as file:
        Readers=csv.reader(file)
        for line in Readers:
            Field_name.append(line)
            if Field_names in Field_name:
                Field_name.remove(Field_names)
        List=[[item for item in rows if item.strip()] for rows in Field_names]
        Validate.append(List)


        Sort=sorted(Field_name)
        #Calculating The Percentage from the Raw data Provided By user(ONLY 25%)
        length=len(removed_whitespaces)
        per=round(length*(25/100))


        #Randomly Selecting the Data For the Sample Data
        count=0
        while True:
            Random=random.randrange(len(removed_whitespaces))
            sample_data=Field_name[Random]
            if sample_data=="":
                continue
            else:
                if Field_names in Sample_data:
                    Sample_data.remove(Field_names)
                Sample_data.append(sample_data)
            if len(Sample_data)==per:
                break
        stripping_white_spaces=[[item for item in rows if item.strip()] for rows in Sample_data]



        #Comparing the Length of Each row With the Assumed Length Which is Field Names length
        assumed_length=Len
        for line in stripping_white_spaces:
            lengths.append(len(line))
        print(assumed_length)


        #Comaparing the Each element frequencies Length with the Next Element Frequency
        for length in lengths:
          if length==assumed_length:
             Matches_Assumed_Length.append(length)
          elif length!=assumed_length:
            Does_Not_Match_Assumed_Length.append(length)

        unique_length_from_Does_Not_Match_Assumed_Length=set(Does_Not_Match_Assumed_Length)
        unique_length_from_Matches_Assumed_Length=set(Matches_Assumed_Length)

        for element in unique_length_from_Does_Not_Match_Assumed_Length:
            count_of_unique_length_from_Does_Not_Match_Assumed_Length=Does_Not_Match_Assumed_Length.count(element)

        for element in unique_length_from_Matches_Assumed_Length:
            count_of_unique_length_from_Matches_Assumed_Length=Matches_Assumed_Length.count(element)


        if len(Does_Not_Match_Assumed_Length)==len(Matches_Assumed_Length):
          Program_Field_name_error="Program Did not able to conclude if the field name is correct or not"
          with open("Error.txt","w",newline="") as file:
                writer=csv.writer(file)
                writer.writerow([Field_names,Program_Field_name_error])

        elif len(Matches_Assumed_Length)>len(Does_Not_Match_Assumed_Length):
            for line in Matches_Assumed_Length:
                if line==assumed_length:
                    pass



        elif len(Does_Not_Match_Assumed_Length)>len(Matches_Assumed_Length):
            lengths_of_rows=[]

            for line in Does_Not_Match_Assumed_Length:
                lengths_of_rows.append(line)
            Unique_lengths=set(lengths_of_rows)

            Most_common_Row_Length=[]
            for RowLength in Unique_lengths:
                Most_common_Frequencies=lengths_of_rows.count(RowLength)
                Most_common_Row_Length.append(Most_common_Frequencies)


            Most_common_Length=max(Most_common_Row_Length)
            for RowLength in Unique_lengths:
                if Most_common_Length==lengths_of_rows.count(RowLength):
                  Frequent_Row_Lengths=RowLength

            field_name_error=[]
            if Frequent_Row_Lengths!=assumed_length:
                Line_error="The Field name are incorrect or Missing"
                field_name_error.append([Field_names,Line_error])
                with open("Error.txt","a",newline="") as file:
                    writer=csv.writer(file)
                    writer.writerow([])
                    writer.writerow(["************ Errors in Field Name ************"])
                    if len(field_name_error)==0:
                         writer.writerow("-----")
                    elif len(field_name_error)>0:
                        for rows in field_name_error:
                            writer.writerow([f"{Field_names}---->{Line_error}"])
                    writer.writerow([])




        elif count_of_unique_length_from_Does_Not_Match_Assumed_Length==count_of_unique_length_from_Matches_Assumed_Length:
            with open("Error.txt","w",newline="") as file:
                Error_message="the Program cant decide which one has majority structure"
                writer=csv.writer(file)
                writer.writerow([])
                writer.writerow(["************ Majority Approach Error ************ "])
                writer.writerow([Error_message])
                writer.writerow([])



        #Getting The Datatypes of the Sample Data
        types=[[int(element) if  element.isdigit() else element for element in row]for row in stripping_white_spaces]
        Data_type=[[type(Data_type).__name__ for Data_type in row]for row in types]
        #print(Data_type)
        #Studying the Row Frequency

        Different_row_frequency=[list (x) for x in set(tuple(row) for row in Data_type )]
        Data_structure_frequency=[]
        for element in Different_row_frequency:
            Counting_the_frequency=Data_type.count(element)
            Data_structure_frequency.append(Counting_the_frequency)

        Most_common_Data_structure_frequency=max(Data_structure_frequency)
        for elements in Different_row_frequency:
            if Most_common_Data_structure_frequency==Data_type.count(elements):
                Majorily_appered_data_type=elements
                print(Majorily_appered_data_type)



        Raw_data1=[]
        validated_raw_data=[]
        invalid_datas_from_raw_data=[]
        with open(dir,"r") as file:
            Raw_data_reader=csv.reader(file)
            for line in Raw_data_reader:
                Raw_data1.append(line)

        with open(dir,"r") as file:
            reader=csv.DictReader(file)
            field_name=reader.fieldnames
            Raw_data1.remove(field_name)

            validation=[[item for item in rows if item.strip()] for rows in Raw_data1]
            invalid_data=["N/A","NA","N.A.","NULL","NONE","NAN","INVALID","UNKNOWN","UNDEFINED","MISSING","NOT AVAILABLE","NOT APPLICABLE","EMPTY","?","abc"]
            for lines in validation[:]:
                if any(item in invalid_data for item in lines):
                        invalid_datas_from_raw_data.append(lines)
                        validation.remove(lines)

            invalid_name="This row contains invalid data"
            for lines in invalid_datas_from_raw_data:
                with open("Error.txt","a",newline="") as file:
                    writer=csv.writer(file)
                    writer.writerow([f" ************ Invalid Data Error ************ "])
                    writer.writerow([])
                    if len(invalid_datas_from_raw_data)==0:
                        writer.writerow("----------")
                    elif len(invalid_datas_from_raw_data)>0:
                            writer.writerow([lines,invalid_name])
                    writer.writerow([])

            Checking_data_type_of_raw_data=[[int(raw_data) if raw_data.isdigit() else raw_data for raw_data in rows] for rows in validation]
            Data_type_of_raw_data=[[type(Data_type_of_raw_data).__name__ for Data_type_of_raw_data in linerow] for linerow in Checking_data_type_of_raw_data]


            Counting_data_that_do_not_match_majority=[]
            with open ("Error.txt","a",newline="") as file:
                writer=csv.writer(file)

                for original_row,data_type_row in zip (validation,Data_type_of_raw_data):

                    if len(original_row)==assumed_length and Majorily_appered_data_type==data_type_row:
                        validated_raw_data.append(original_row)

                    elif len(original_row)!=assumed_length and Majorily_appered_data_type!=data_type_row:
                        row_error="Does not match majority of rows's length or the data inferences"
                        Counting_data_that_do_not_match_majority.append([f"{original_row}--->{row_error}"])

                    elif len(original_row)!=assumed_length and Majorily_appered_data_type==data_type_row:
                        validated_raw_data.append(original_row)

                    elif len(original_row)==assumed_length and Majorily_appered_data_type!=data_type_row:
                         Row_Error="Does not match majority of the data inferences"
                         Counting_data_that_do_not_match_majority.append([f"{original_row}--->{Row_Error}"])
                writer.writerow([])
                writer.writerow([" ************ Majority and Length Errors ************ "])
                if len(Counting_data_that_do_not_match_majority)==0:
                    writer.writerow(["----------"])
                elif len(Counting_data_that_do_not_match_majority)>0:
                    for data in Counting_data_that_do_not_match_majority:
                        writer.writerow(data)
                    writer.writerow([])



        #removed_duplicate_records_from_raw_data=[list(elements) for elements in set(tuple(rows)for rows in validated_raw_data)]

        dupliacate_rows=[]
        for rows in validated_raw_data:
                        if validated_raw_data.count(rows)>1:
                            if rows not in dupliacate_rows:
                                dupliacate_rows.append(rows)
                                validated_raw_data.remove(rows)


        #print(Validation_rows)
        Unique_dupliacate_rows=set(tuple(row) for row in dupliacate_rows)
        duplicate_error="This are duplicate rocords in the data hence the first copy is retained while the other one was removed"
        with open("Error.txt","a",newline="") as file:
                writer=csv.writer(file)
                writer.writerow([])
                writer.writerow([f"  ************ Duplicate Records Errors ************  "])
                if Unique_dupliacate_rows:
                     for data in Unique_dupliacate_rows:
                        writer.writerow([f"{data}--->{duplicate_error}"])
                else:
                        writer.writerow(["----------"])
                writer.writerow([])

        #matching_data_types_and_id_coloum(Field_names)
        ids=[]
        duplicate_id=[]
        reporting_duplicate_ids_with_records=[]
        id_with_rows=[]
        cleaned_raw_data = []

        for FieldNames in Field_names:
                if  FieldNames.endswith("_id") or FieldNames.startswith("id_") or FieldNames.endswith("id"):
                    id_with_rows.append(FieldNames)

        if  id_with_rows:
            id_duplicate_check=Field_names.index(id_with_rows[0])


            seen_filtered_ids = set()
            for row in validated_raw_data:
                current_id = row[id_duplicate_check]
                if current_id in seen_filtered_ids:
                    duplicate_id.append(current_id)
                    reporting_duplicate_ids_with_records.append(row)
                else:
                    seen_filtered_ids.add(current_id)
                    cleaned_raw_data.append(row)



        with open("Error.txt","a",newline="") as file:
            writer=csv.writer(file)
            Duplicate_id_Error="Their are two copies of this Id"
            writer.writerow([])
            writer.writerow([f" ************ Duplicate Id ************ "])

            if reporting_duplicate_ids_with_records:
                for ids in reporting_duplicate_ids_with_records:
                    writer.writerow([ids,Duplicate_id_Error])
            else :
                writer.writerow(["----------"])
            writer.writerow([])
        for rows in reporting_duplicate_ids_with_records:
                validated_raw_data.remove(rows)
        matching_data_types_and_id_coloum(validated_raw_data)

def matching_data_types_and_id_coloum(types):
    with open(dir,"r") as file:
        reader=csv.DictReader(file)
        field_name=reader.fieldnames
    with open ("Filtered.txt","w",newline="") as file:
        writer=csv.writer(file)
        writer.writerow(field_name)
        for rows in types:
            writer.writerow(rows)




if __name__=="__main__":
    main()
