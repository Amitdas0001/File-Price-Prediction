# Flight Price Prediction

A machine learning project that predicts domestic flight ticket prices in India based on flight details. The model is trained on real flight data and served through a Streamlit web application.

---

## Project Structure

```
Flight completed/
├── Flight.ipynb       # Model training and EDA notebook
├── app.py             # Streamlit web app
├── model.pkl          # Trained and serialized model
├── flight.csv         # Dataset
├── requirements.txt   # Dependencies
└── README.md
```

---

## Dataset

The dataset (`flight.csv`) contains Indian domestic flight records with the following columns:

- `airline` — Airline name
- `source_city` — Departure city
- `destination_city` — Arrival city
- `departure_time` — Time of departure (Morning, Evening, etc.)
- `arrival_time` — Time of arrival
- `stops` — Number of stops (zero, one, two_or_more)
- `class` — Seat class (Economy / Business)
- `duration` — Flight duration in hours
- `days_left` — Days remaining before departure
- `price` — Ticket price in INR (target variable)

---

## Setup

**1. Clone the repository and navigate to the project folder.**

**2. Create a virtual environment:**

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS/Linux
```

**3. Install dependencies:**

```bash
pip install -r requirements.txt
```

---

## Running the App

```bash
streamlit run app.py
```

Open `http://localhost:8501` in your browser. Select the flight details from the dropdowns, enter the duration and days left, then click **Predict Price** to get the estimated fare.

---

## Model

The model was trained in `Flight.ipynb` using scikit-learn. It takes the 9 input features listed above and predicts the ticket price. The trained model is saved as `model.pkl` using joblib and loaded at runtime by the app.

---

## Dependencies

- Python 3.8+
- streamlit
- pandas
- scikit-learn
- joblib
- numpy

See `requirements.txt` for exact versions.

---

## Notes

- This project was built as part of the CampusX ML course.
- The dataset and model are included in the repository for convenience.
