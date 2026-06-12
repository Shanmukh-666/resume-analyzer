import pickle

skills = [
    "python", "pandas", "numpy", "scikit-learn", "xgboost", "streamlit",
    "machine learning", "deep learning", "nlp", "natural language processing",
    "sql", "mysql", "postgresql", "mongodb", "excel", "power bi", "tableau",
    "matplotlib", "seaborn", "tensorflow", "keras", "pytorch", "aws", "docker",
    "git", "github", "linux", "flask", "fastapi", "api", "data analysis",
    "data science", "feature engineering", "classification", "regression",
    "clustering", "recommendation system", "computer vision"
]

with open("model.pkl", "wb") as f:
    pickle.dump({"skills": skills}, f)

print("model.pkl created successfully")