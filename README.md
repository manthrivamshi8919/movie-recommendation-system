# Movie Recommendation System

A Streamlit-based movie recommendation application that suggests movies based on user preferences and similarities.

## Features

- **Movie Recommendations**: Provides personalized movie recommendations based on various factors
- **Interactive UI**: Built with Streamlit for an easy-to-use web interface
- **Machine Learning**: Uses algorithms to find similar movies based on features

## Prerequisites

- Python 3.7 or higher
- pip package manager

## Installation

1. Clone this repository:
   ```
   git clone <repository-url>
   ```

2. Navigate to the project directory:
   ```
   cd Movie_recommendation
   ```

3. Create a virtual environment (optional but recommended):
   ```
   python -m venv myenv
   myenv\Scripts\activate  # On Windows
   ```

4. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Generate the movie similarity data:
   ```
   python pickle_generator.py
   ```

2. Run the Streamlit application:
   ```
   streamlit run app.py
   ```

3. Open your browser and go to `http://localhost:8501`

## Files Description

- `app.py`: Main Streamlit application file
- `pickle_generator.py`: Script to generate pickle files for movie similarity data
- `requirements.txt`: List of required Python packages
- `.gitignore`: Specifies files and directories to ignore in Git

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is open-source and available under the MIT License.