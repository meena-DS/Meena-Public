import csv
import os.path
def Add_expense():
    Exit_Cnd="y"
    table = []

    while  Exit_Cnd == "y":
        Dt_of_Exp=input("Enter data of expense in the form of YYYY-MM-DD :")
        Cat=input("Category of expense :")
        Spent_Amount=float(input('Enter Amount :'))
        Desc=input("Brief description of expense :")
     
        Exp_Tracking ={}
        Exp_Tracking["dt"]= Dt_of_Exp
        Exp_Tracking["cat"]= Cat
        Exp_Tracking["amt"]=Spent_Amount
        Exp_Tracking["desc"]= Desc

        
        table.append(Exp_Tracking)

        Exit_Cnd =input("Do you want to add more expense(y or n)?")

    return table

        #for key, value in Exp_Tracking.items():
           #print(f"{key}: {value}")

def View_expense(exp_list):

    saved_list=[]

    for i,d in enumerate(exp_list):
        
        if not d['dt'] or not d['cat'] or not d['amt'] or not d['desc']:
            print ("Getting empty values in expense details;hence removing and not saving")
            print(f"{d['dt']}  {d['cat']} ,  {d['amt']} , {d['desc']}")
        else :  
            Final_Exp_Tracking ={}
            Final_Exp_Tracking["dt1"]= d['dt']
            Final_Exp_Tracking["cat1"]= d['cat']
            Final_Exp_Tracking["amt1"]=d['amt']
            Final_Exp_Tracking["desc1"]= d['desc']
 
            saved_list.append(Final_Exp_Tracking)    

    for j,e in enumerate(saved_list):  
        print("*******Valid Entries that can be saved in File************") 
        print(f"{j+1} - {e['dt1']} , {e['cat1']} ,  {e['amt1']} , {e['desc1']}") 

    return(saved_list)    

def save_expense(saved_exp) :
    file = r"C:\Users\iyapp\expense.csv"
    has_header=False
    if os.path.isfile(file) and os.path.getsize(file) > 0: 
        with open(file, 'r') as rfile:
            print("File Read")
            sniffer = csv.Sniffer()
        # Read a portion of the file to analyze
            has_header = sniffer.has_header(rfile.read(2048))
        rfile.close()   
 
    if has_header==False:
        with open(file, 'w') as wfile:
            header = "Dateof Exp,Category,Amount_Spent,Description"
            wfile.write(header + "\n")
            for k,m in enumerate(saved_exp): 
                wfile.write(f"{m['dt1']},{m['cat1']} ,  {m['amt1']} , {m['desc1']}" + "\n") 
        wfile.close()        
    else:
        with open(file, 'a') as afile:
            for k,m in enumerate(saved_exp): 
                afile.write(f"{m['dt1']},{m['cat1']} ,  {m['amt1']} , {m['desc1']}" + "\n") 
        afile.close()   

def load_expense():
    file = r"C:\Users\iyapp\expense.csv"
    if os.path.isfile(file) and os.path.getsize(file) > 0: 
        with open(file, 'r', encoding='utf-8') as rfile:
            contents = rfile.read()
            print(contents)
        rfile.close()    
    else:
        print("File does not exist")    

def track_budget():
    tot_amt = int(input("Enter the total amount to budget for the month: "))
    total_spent = 0.0
    file_path = r"C:\Users\iyapp\expense.csv"
    
    if os.path.isfile(file_path) and os.path.getsize(file_path) > 0:
        with open(file_path, 'r', encoding='utf-8') as tfile:
            # Use skipinitialspace=True to handle spaces after commas
            reader = csv.DictReader(tfile, skipinitialspace=True)
            
            # Clean fieldnames by stripping any leading/trailing whitespace
            reader.fieldnames = [name.strip() for name in reader.fieldnames]
            
            target_col = 'Amount_Spent'
            if target_col not in reader.fieldnames:
                print(f"Available columns: {reader.fieldnames}")
                raise ValueError(f"Column '{target_col}' not found.")

            # Loop must be outside the 'if target_col not in...' check
            for row in reader:
                try:
                    val = row[target_col]
                    if val: # Ensure the field isn't empty
                        total_spent += float(val)
                except ValueError:
                    continue # Skip non-numeric rows
        
        print(f"Total spent: {total_spent:.2f}")
        Remaining_budget=tot_amt - total_spent
        if Remaining_budget <= 0.00:
            print("!!!!!!!!!WARNING YOU HAVE EXCEEDED BUDGET!!!!!")
            print(f"Remaining budget: {tot_amt - total_spent:.2f}")
        else:
            print(f"Remaining budget: {tot_amt - total_spent:.2f}")   
    else:
        print("File not found or is empty.")

# interactive_menu
def interactive_menu():
    print("\n=== Menu ===")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Set and track the budget")
    print("4. Save Expenses")
    print("5. Exit")   
# Main function
def main():
    load_expense()

    while True:
        interactive_menu()

        choice = input("Choose 1-5: ")

        if choice == '1':
            exp_list = Add_expense()
        elif choice == '2':
            saved_exp=View_expense(exp_list)
        elif choice == '3':
            track_budget()
        elif choice == '4':
            save_expense(saved_exp)
        elif choice == '5':
            save_expense(saved_exp)
            break
        else:
            print("Pease Enter A Number from 1 To 5")

if __name__ == "__main__":
    main()         

