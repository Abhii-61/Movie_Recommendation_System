# 🎬 Movie Recommendation System

A Machine Learning-powered Movie Recommendation System built using **Python**, **Streamlit**, and **TMDB API** that recommends movies similar to the user's selection using **Content-Based Filtering** and **Cosine Similarity**.

---

# 🚀 Live Demo


```bash
https://movierecommendationsystem-vkms6dwubjdbp7cdnkdy8z.streamlit.app/
```

---


# 📌 Features

✅ Content-Based Movie Recommendation  
✅ Cosine Similarity Algorithm  
✅ Interactive Streamlit Web App  
✅ TMDB API Integration for Movie Posters  
✅ Netflix-inspired Dark UI  
✅ Fast and Responsive Recommendations  
✅ Clean and User-Friendly Interface  

---

# 🛠️ Tech Stack

## Programming Language
- Python

## Libraries & Frameworks
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Pickle
- Requests

## Machine Learning Concepts
- NLP-based Feature Engineering
- Vectorization
- Cosine Similarity
- Recommendation Systems

## API Used
- TMDB (The Movie Database) API

---

# 📂 Project Structure

```bash
Movie_Recommendation_System/
│
├── app.py
├── movie_dict.pkl
├── similarity.pkl
├── movies.csv
├── requirements.txt
├── README.md
└── assets/
    └── screenshots/
```

---

# ⚙️ How It Works

The recommendation system uses **Content-Based Filtering** to recommend movies.

## Workflow:
1. Movie dataset preprocessing
2. Feature extraction from:
   - Genres
   - Keywords
   - Cast
   - Crew
   - Overview
3. Creation of tags
4. Text vectorization
5. Cosine similarity calculation
6. Top similar movie recommendations

---

# 🧠 Recommendation Logic

The system recommends movies based on similarity scores.

It converts movie information into vectors and calculates similarity using cosine similarity.

Movies with the highest similarity scores are recommended to the user.

---


# 📦 Installation & Setup

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/Abhii-61/Movie_Recommendation_System.git
```

## 2️⃣ Navigate to Project Folder

```bash
cd Movie_Recommendation_System
```

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

## 4️⃣ Run the Application

```bash
streamlit run app.py
```

---

# 🔑 TMDB API Setup

1. Create an account on TMDB  
2. Generate your API Key  
3. Replace the API key in `app.py`

```python
api_key = "YOUR_API_KEY"
```

---

# 📊 Dataset

The project uses the TMDB Movies Dataset containing:
- Movie Titles
- Genres
- Keywords
- Cast
- Crew
- Overview

---

# 🎯 Future Improvements

- Collaborative Filtering
- Hybrid Recommendation System
- User Authentication
- Watchlist Feature
- Search Autocomplete
- Mood-Based Recommendations
- Movie Ratings Integration

---

# 💡 Learning Outcomes

Through this project, I learned:
- Recommendation System Architecture
- Machine Learning Workflow
- Feature Engineering
- Cosine Similarity
- Streamlit Deployment
- API Integration
- UI/UX Design Basics

---

# 👨‍💻 Author

## Abhishek Yadav

- GitHub: https://github.com/Abhii-61
- LinkedIn: https://www.linkedin.com/in/yadavabhishek2005/

---

# ⭐ Support

If you liked this project:

⭐ Star the repository  
🍴 Fork the project  
🛠️ Contribute to improvements  

---

# 📜 License

This project is for educational purposes only.