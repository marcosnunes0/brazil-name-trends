# Brazil Name Trends

A simple web app to visualize the popularity of the names in Brazil over the decades, using data from the IBGE (Brazilian Institute of Geography and Statistics) 2010 Census.

![Brazil Name Trends Web App](assets/Brazil-Name-Trends-Web-App.png)

## 📖 About the Project

This application allows you to enter a first name and see its frequency of use across different decades in Brazil. It fetches data directly from the official IBGE API and presents it in two ways:

* 📊 A table showing the absolute frequency of the name for each decade.
* 📈 A line chart visualizing the name's popularity trend over time.

This was a simple project developed to practice data consumption from an API REST and data visualization.

## ✨ Features

* 🔍 Search for any first name.
*  📊 View the frequency of the name per decade in a data table.
*  📈 Visualize the popularity trend with an interactive line chart.
*  🎨 Simple and intuitive user interface.

## 💻 Technologies Used

*   **Backend:** Python
*   **Web Framework:** Streamlit
*   **Data Manipulation:** Pandas
*   **API Communication:** Requests

## 🚀 Getting Started

To run this project locally, follow these steps.

### Prerequisites

Make sure you have Python 3.8+ installed on your system.

### Installation

1.  Clone the repository to your local machine:
    ```sh
    git clone https://github.com/YOUR_USERNAME/Popularidades-de-Nomes-IBGE.git
    ```
2.  Navigate to the project directory:
    ```sh
    cd brazil-name-trends-main
    ```
3.  Install the required Python packages:
    ```sh
    pip install -r requirements.txt
    ```
    *(If `requirements.txt` is empty, you can install the packages manually: `pip install streamlit pandas requests`)*

### ▶️ Running the Application

1.  Run the Streamlit app from your terminal:
    ```sh
    streamlit run app.py
    ```
2.  The application will open in your default web browser.

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for more details.

---

*Data source: IBGE, Censo Demográfico 2010.*