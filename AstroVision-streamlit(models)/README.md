---

# AstroVision 🚀

---

**AstroVision** is a Streamlit application that allows you to experiment with **Kepler** and **LightCurve** models for planet prediction and interactive data visualization.

---

## 1️⃣ Create and Activate a Virtual Environment (.venv) on Windows

1. Open the terminal inside the project folder.
2. Create a virtual environment with Python 3.11:

```bash
py -3.11 -m venv .venv
```

3. Activate the virtual environment:

```bash
.venv\Scripts\activate
```

> 💡 After activation, you will see the environment name (e.g., `.venv`) at the beginning of the terminal line.

---

## 2️⃣ Install Required Dependencies

After activating the virtual environment, install all required packages from `requirements.txt`:

```bash
pip install -r requirements.txt
```

---

## 3️⃣ Run the Project

Once the dependencies are installed and the environment is activated, run the Streamlit application:

```bash
streamlit run main.py
```

* The browser will automatically open with a local URL (localhost) displaying the application.
* If it does not open automatically, copy the link shown in the terminal and paste it into your browser.

---

## 4️⃣ Notes

* To deactivate the virtual environment:

```bash
deactivate
```

* Every time you want to run the project, make sure to activate the `.venv` environment first.
* Ensure that the model files exist inside the `models/` directory as referenced in the code:

```
models/final_catboost_model_for_kepler.pkl
models/best_model_lightcurve.h5
```

---

## 5️⃣ Project Structure

* `main.py` → Main application file
* `models/` → Directory containing saved models
* `requirements.txt` → Required project dependencies
* `README.html` → User guide (HTML version)

---

If you'd like, I can also format it with badges (Python version, Streamlit, license, etc.) for a more professional GitHub-style README.
