
import numpy as np
import matplotlib.pyplot as plt

# Study hours and quiz marks
study_hours = [1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0]
quiz_marks = [42, 48, 55, 62, 68, 74, 81, 88]

# Statistical calculations
print("Mean:", np.mean(study_hours))
print("Median:", np.median(study_hours))
print("Population Variance:", np.var(study_hours))
print("Sample Variance:", np.var(study_hours, ddof=1))
print("Standard Deviation:", np.std(study_hours))

# Dot product
vector1 = [1, 2, 3]
vector2 = [4, 5, 6]
print("Dot Product:", np.dot(vector1, vector2))

# Covariance and correlation
print("Covariance:", np.cov(study_hours, quiz_marks)[0, 1])
print("Correlation:", np.corrcoef(study_hours, quiz_marks)[0, 1])

# Outlier test
outlier_data = study_hours.copy()
outlier_data[-1] = 25.0

print("\nOutlier Test")
print("Original Mean:", np.mean(study_hours))
print("Outlier Mean:", np.mean(outlier_data))
print("Original Median:", np.median(study_hours))
print("Outlier Median:", np.median(outlier_data))
print("Original Variance:", np.var(study_hours))
print("Outlier Variance:", np.var(outlier_data))

# Constant vector test
constant_data = [5, 5, 5, 5, 5, 5, 5, 5]
print("\nConstant Vector Test")
print("Standard Deviation:", np.std(constant_data))

# Correlation with constant data is undefined
print("Correlation: Undefined (zero standard deviation)")
