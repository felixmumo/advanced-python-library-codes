#Write a Python program that uses functions together with pandas and matplotlib to analyze one-dimensional student marks data.
#You are given the following dataset:
#[45, 67, 78, 56, 89, 90, 34, 76, 88, 54, 
 #69, 73, 81, 47, 92, 60, 71, 84, 58, 77]
#Requirements:
#a) Create a function named load_marks() that:                                                            (5 Marks)
#• Converts the list into a pandas Series
#• Returns the Series
#b) Create a function named calculate_statistics(marks) that:
#• Calculates the mean
# Calculates the median
# Calculates the mode
#• Calculates the standard deviation
#• Calculates the variance
#• Returns all computed values                                                                                           (8 Marks)
#c) Create a function named generate_charts(marks) that:
#• Generates a histogram of the marks
#• Generates a boxplot of the marks
#• Displays the charts using matplotlib                                                                                (6 Marks)
#d) The program should display:
#• Highest mark
#• Lowest mark
#• Range
#• Number of students scoring above 70
#• All calculated statistical values                                                                                        (6 Marks)
import pandas as pd
import matplotlib.pyplot as plt
def load_marks():
    marks_list = [45, 67, 78, 56, 89, 90, 34, 76, 88, 54,
                  69, 73, 81, 47, 92, 60, 71, 84, 58, 77]
    marks_series = pd.Series(marks_list)
    return marks_series 
marks_series = load_marks()
print(marks_series)
def calculate_statistics(marks):
    mean=marks_series.mean()
    median=marks_series.median()    
    mode=marks_series.mode()[0]
    std_dev=marks_series.std()
    variance=marks_series.var()
    return mean, median, mode, std_dev, variance
mean, median, mode, std_dev, variance = calculate_statistics(marks_series)
print("Mean:", mean)
print("Median:", median)    
print("Mode:", mode)
print("Standard Deviation:", std_dev)
print("Variance:", variance)
def generate_charts(marks):
    plt.figure(figsize=(12, 5))
    plt.subplot(1, 2, 1)
    plt.hist(marks, bins=10, color='blue', edgecolor='black')
    plt.title('Histogram of Marks')
    plt.xlabel('Marks')
    plt.ylabel('Frequency')
    plt.subplot(1, 2, 2)
    plt.boxplot(marks, vert=False)
    plt.title('Boxplot of Marks')
    plt.xlabel('Marks')
    plt.tight_layout()
    plt.show()
generate_charts(marks_series)
highest_mark = marks_series.max()
lowest_mark = marks_series.min()
mark_range = highest_mark - lowest_mark
students_above_70 = (marks_series > 70).sum()
print("Highest Mark:", highest_mark)    
print("Lowest Mark:", lowest_mark)
print("Range:", mark_range)
print("Number of students scoring above 70:", students_above_70)
print("Mean:", mean)
print("Median:", median)    
print("Mode:", mode)
print("Standard Deviation:", std_dev)
print("Variance:", variance)
    
