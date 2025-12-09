# Spotify and YouTube Music Trends Analysis Application

This project is a Streamlit application designed for analyzing trends in Spotify and YouTube Music. The application provides insights into popular genres, songs, and their trends over time.

## Project Structure

- **src/**: Contains the main application code.
  - **app.py**: Entry point for the Streamlit application, setting up routing for different pages.
  - **pages/**: Contains individual pages for different sections of the application.
    - **top_left_account.py**: Displays user account information.
    - **top_right_analysis.py**: Visualizes trend analysis results.
    - **middle_trends.py**: Shows trends in genres and songs from Spotify and YouTube Music.
    - **bottom_trend_evolution.py**: Displays the evolution of trends over time.
  - **components/**: Contains reusable components for the application.
    - **layout.py**: Defines the overall layout of the application in a three-row, two-column format.
    - **charts.py**: Provides chart components for visualizing trend and genre data.
    - **widgets.py**: Defines UI widgets for filters and selections.
  - **services/**: Contains clients for external APIs.
    - **spotify_client.py**: Handles communication with the Spotify API.
    - **ytm_client.py**: Handles communication with the YouTube Music API.
  - **data/**: Contains data loading and schema definitions.
    - **loaders.py**: Functions for loading data from APIs.
    - **schemas.py**: Defines data schemas for clarity.
  - **analysis/**: Contains functions for analyzing trends and genres.
    - **trend_analysis.py**: Functions for trend analysis.
    - **genre_analysis.py**: Functions for genre analysis.
  - **utils/**: Contains helper functions for common tasks.
    - **helpers.py**: Provides utility functions.

- **notebooks/**: Contains Jupyter Notebooks for data exploration and analysis.
  - **exploration.ipynb**: Notebook for exploratory data analysis.

- **data/**: Directory for storing raw data.
  - **raw/**: Contains raw data files.

- **tests/**: Contains test files for the application.
  - **test_services.py**: Tests for the service layer.
  - **test_analysis.py**: Tests for the analysis layer.

- **.streamlit/**: Contains configuration files for Streamlit.
  - **config.toml**: Streamlit configuration settings.

- **.gitignore**: Specifies files and directories to be ignored by Git.

- **requirements.txt**: Lists project dependencies.

## Getting Started

1. Clone the repository:
   ```
   git clone <repository-url>
   ```

2. Navigate to the project directory:
   ```
   cd spotify-ytm-trends
   ```

3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

4. Run the Streamlit application:
   ```
   streamlit run src/app.py
   ```

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.