#Meaning:
     Data inference:- What data type each roe contains
     e.g:- integer,float,string etc

     length:- How many elements are in a list in this case a row
     e.g:- [45,78,99,46]
     so the length will be 4 because Their are Four elements in a list

#Summary:
     The Programs Goal is to Completely Skip ETL as a whole .
     What do I mean by that?
     The user will provide any type of .csv Data the Program will Validate.
     The data based on the Data That User Provided in Simple terms a Generalized ETL that can work on any Type of data.

     How does it works?
     step1:- The .csv reads the 25% data understands it length and as well as the data inference
     step2:- Compare that to all the raw data
     Step3:- Report the data that did not match the majority as well as write the data that meet the majority

     You would be asking what will happen if their is not majority?
     Then it won't be processed in the First place. Since the program need to know what is actually going on with the Raw data.

     Which Validation are placed in the program?
     General ones that can be find commonly in major raw data like duplicate rows, duplicate ID as well as the length and data inference Validation.

     What are duplicate ID and duplicate records?
     duplicate ID:- means a same ID used two places at the same the same
     duplicate records:- similar to duplicate ID but instead of ID it detects records

     Note:
          The First appeared Duplicate ID and records are retained while the second ones are out in error report

     What does 25% Sampling do?
     25% sampling is used to understand the data that user provided mostly to understand it length as well as data inference.
     Note:
          Sampling is selected randomly


#Technical
     Technically how it actually works?
     step1:- .csv reads the 25% of raw data
     Step2:- Then it gets the Majority appeared length as well as data inference
     step3:- Compare it with raw data
     step4:- Then Duplicate ID and records validation and write those errors in [Error.txt]
     step5:- Write the data that matches the majority in [Filtered.txt]

#Assumption
    What did i assume in the whole Program?
    The Program assumed that the first appeared ID will be a primary key.
    Other then that nothing is assumed and left it to the raw data that user provided

#Limitation
    What are limitation of the Program?
    first is redundancy it reads the same data twice during reading to understand the majorities length and data inference and when comparing it to the other raw data to validate it.
    second is when the program assumed that the the first appeared ID is primary key and other are not so it treats them as other data's.
    Third the 25% sample may not always represent the entire dataset.
    lastly the program does not have the SQL side of code to load it into database.


#Optimization and Future improvements:
     First i will try to optimize the 25% random sampling so it wont be redundant
     second SQL integration to load it in a structured Form.

Note:
     Remember to clean Error.txt before running on second dataset !
