# 🏏 IPL Dataset Analytics

## 🎯 Aim
To convert raw IPL open data (**run-by-run records**) into meaningful **charts and visualizations** that tell the story of the tournament.  

---

## 📂 Raw Data
The dataset used for this project is sourced from [Kaggle: IPL Dataset](https://www.kaggle.com/manasgarg/ipl/version/5).  

> ⚠️ Note: You may need to collect additional sources on your own (e.g., country of origin for umpires).

---

## 📌 Instructions
1. Download all the required datasets.  
2. Initialize a **Python project** in a separate virtual environment (`venv`).  
3. Enable **pylint** for linting and best practices.  
4. Maintain this project in a **separate GitLab repository**.  
5. Ensure this repository contains a proper **README.md** with instructions to run the project. ✅  

---

## 🛠️ Tech Stack
- **Python 3.x**  
- **Pandas** (data manipulation)  
- **Matplotlib** (visualization)  
- **NumPy**  

---

## 📊 Problems & Solutions

### 1. Total Runs Scored by Team
- Plot a chart of the **total runs scored by each team** over the history of IPL.  
- Hint: use the `total_runs` field.  

### 2. Top Batsmen for Royal Challengers Bangalore (RCB)
- Filter matches played by **RCB**.  
- Plot total runs scored by the **Top 10 batsmen** representing RCB across IPL history.  

### 3. Foreign Umpire Analysis
- Obtain country of origin for all umpires.  
- Plot the **number of foreign umpires by country**.  
- Exclude Indian umpires (to avoid domination of chart).  

### 4. Stacked Chart of Matches Played by Team by Season
- Plot a **stacked bar chart** showing:  
  - Number of games played  
  - By team  
  - By season  

### 5. Number of Matches Played per Year
- Plot a bar chart of **matches per year** across IPL history.  

### 6. Number of Matches Won per Team per Year
- Plot a **stacked bar chart** of the number of wins:  
  - By team  
  - By season  

### 7. Extra Runs Conceded per Team in 2016
- Plot a **bar chart** showing extra runs conceded by each team during the **2016 season**.  

### 8. Top 10 Economical Bowlers in 2015
- Plot a **bar chart** of the **Top 10 most economical bowlers** in IPL **2015**.  

---

## ▶️ How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/Saikrishneela
   cd ipl-data-analytics
