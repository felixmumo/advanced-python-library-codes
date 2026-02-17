## A college requires a Python program to process and analyze two-dimensional student performance data using openpyxl, pandas, and matplotlib. Use the dataset: Student-Math-English-ICT where A(78,65,80), B(56,70,75), C(90,88,92), D(67,72,60), E(85,79,88), F(73,68,70), G(60,75,65), H(88,84,91), I(92,90,94), J(70,66,72). Requirements: (a) Create a function create_excel_file() that uses openpyxl to create student_scores.xlsx, inserts the dataset into Sheet1, and saves the file (6 Marks). (b) Create a function process_data() that loads the Excel file using pandas, calculates total and average marks per student, calculates subject averages, adds a "Grade" column based on Average (80+ = A, 70–79 = B, 60–69 = C, below 60 = D), and returns the processed DataFrame (8 Marks). (c) Create a function perform_statistical_analysis(df) that computes the correlation matrix, identifies the two subjects with the highest correlation, and returns the correlation matrix (4 Marks). (d) Create a function generate_visualizations(df) that creates a bar chart of subject averages, a line graph comparing student performance, and a pie chart of grade distribution (5 Marks). (e) Create a function export_summary(df, correlation) that uses openpyxl to create a new sheet named "Summary", inserts subject averages, the top performing student, and correlation results, and saves the workbook (2 Marks).
import openpyxl
import pandas as pd
import matplotlib.pyplot as plt
def create_excel_file():
    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = "Sheet1"
    data = [
        ["Student", "Math", "English", "ICT"],
        ["A", 78, 65, 80],
        ["B", 56, 70, 75],
        ["C", 90, 88, 92],
        ["D", 67, 72, 60],
        ["E", 85, 79, 88],
        ["F", 73, 68, 70],
        ["G", 60, 75, 65],
        ["H", 88, 84, 91],
        ["I", 92, 90, 94],
        ["J", 70, 66, 72]
    ]
    for row in data:
        sheet.append(row)
    workbook.save("student_scores.xlsx")    
create_excel_file()
def process_data(): 
    df = pd.read_excel("student_scores.xlsx", sheet_name="Sheet1")
    df["Total"] = df[["Math", "English", "ICT"]].sum(axis=1)
    df["Average"] = df[["Math", "English", "ICT"]].mean(axis=1)
    subject_averages = df[["Math", "English", "ICT"]].mean()
    def assign_grade(avg):
        if avg >= 80:
            return 'A'
        elif avg >= 70:
            return 'B'
        elif avg >= 60:
            return 'C'
        else:
            return 'D'
    df["Grade"] = df["Average"].apply(assign_grade)
    return df, subject_averages
df, subject_averages = process_data()
print(df)
print("Subject Averages:\n", subject_averages)
def perform_statistical_analysis(df):   
    correlation_matrix = df[["Math", "English", "ICT"]].corr()
    highest_correlation = correlation_matrix.unstack().sort_values(ascending=False)
    highest_correlation = highest_correlation[highest_correlation < 1].drop_duplicates()
    top_subjects = highest_correlation.index[0]
    print("Correlation Matrix:\n", correlation_matrix)
    print("Highest Correlation between:", top_subjects)
    return correlation_matrix
correlation_matrix = perform_statistical_analysis(df)
def generate_visualizations(df):
    plt.figure(figsize=(15, 5))
    plt.subplot(1, 3, 1)
    subject_averages = df[["Math", "English", "ICT"]].mean()
    subject_averages.plot(kind='bar', color=['blue', 'orange', 'green'])
    plt.title('Subject Averages')
    plt.ylabel('Average Marks')
    plt.subplot(1, 3, 2)
    for student in df["Student"]:
        plt.plot(["Math", "English", "ICT"], df[df["Student"] == student][["Math", "English", "ICT"]].values.flatten(), marker='o', label=student)
    plt.title('Student Performance Comparison')
    plt.ylabel('Marks')
    plt.legend()
    plt.subplot(1, 3, 3)
    grade_counts = df["Grade"].value_counts()
    grade_counts.plot(kind='pie', autopct='%1.1f%%', colors=['gold', 'lightblue', 'lightcoral', 'lightgreen'])
    plt.title('Grade Distribution')
    plt.ylabel('')
    plt.tight_layout()
    plt.show()
generate_visualizations(df)
def export_summary(df, correlation):
    workbook = openpyxl.load_workbook("student_scores.xlsx")
    summary_sheet = workbook.create_sheet(title="Summary")
    summary_sheet.append(["Subject", "Average"])
    for subject, avg in subject_averages.items():
        summary_sheet.append([subject, avg])
    top_student = df.loc[df["Average"].idxmax()]["Student"]
    summary_sheet.append([])
    summary_sheet.append(["Top Performing Student", top_student])
    summary_sheet.append([])
    summary_sheet.append(["Correlation Matrix"])
    for row in correlation.itertuples():
        summary_sheet.append(row)
    workbook.save("student_scores.xlsx")
export_summary(df, correlation_matrix)  
