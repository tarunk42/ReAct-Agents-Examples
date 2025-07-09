# 🤖 LLM Agent Example

A comprehensive Python project demonstrating the implementation of **ReAct (Reasoning + Acting) agents** using LangChain and LangGraph. This project showcases practical AI agent development with real-world tools for weather, search, finance, and date operations.

## 📋 Table of Contents

- [🚀 Features](#-features)
- [🛠️ Tech Stack](#️-tech-stack)
- [📁 Project Structure](#-project-structure)
- [⚡ Quick Start](#-quick-start)
- [🔧 Installation](#-installation)
- [🔑 API Keys Setup](#-api-keys-setup)
- [🎯 Usage](#-usage)
- [📚 Notebooks](#-notebooks)
- [🤝 Contributing](#-contributing)
- [📄 License](#-license)

## 🚀 Features

- ✅ **ReAct Agent Implementation**: Full-featured reasoning and acting agent using LangGraph
- 🌤️ **Weather Tool**: Real-time weather data from OpenWeatherMap API
- 🔍 **Search Tool**: Web search capabilities using Serper API
- 📅 **Date Tool**: Current date retrieval in multiple formats
- 📈 **Financial Tools**: Stock and cryptocurrency data (in development)
- 📊 **Jupyter Notebooks**: Extensive experimentation and learning resources
- 🔄 **Streaming Responses**: Real-time agent response streaming
- 🛡️ **Secure Configuration**: Environment-based API key management

## 🛠️ Tech Stack

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=chainlink&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-FF6B35?style=for-the-badge&logo=graph&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![Yahoo Finance](https://img.shields.io/badge/Yahoo_Finance-720E9E?style=for-the-badge&logo=yahoo&logoColor=white)
![CoinGecko](https://img.shields.io/badge/CoinGecko-8DC63F?style=for-the-badge&logo=coingecko&logoColor=white)

</div>

### Core Dependencies
- **Python 3.13+**
- **LangChain Core & Community**
- **LangGraph** - Agent orchestration
- **OpenAI API** - LLM backend
- **Requests** - HTTP client
- **python-dotenv** - Environment management
- **yfinance** - Financial data
- **aiohttp** - Async HTTP requests

## 📁 Project Structure

```
llm_agent_example/
├── react_agent/                 # Main agent implementation
│   ├── main.py                 # Agent execution script
│   ├── config.py               # API configuration
│   ├── current_date_tool.py    # Date tool implementation
│   ├── weather_tool.py         # Weather tool implementation
│   └── serper_tool.py          # Search tool implementation
├── notebooks/                   # Jupyter notebooks for experiments
│   ├── Finance_agent.ipynb     # Financial agent experiments
│   ├── Langchain_agents.ipynb  # Basic LangChain agents
│   ├── ReAct_agent.ipynb       # ReAct agent implementation
│   ├── weather_agent.ipynb     # Weather-focused agents
│   └── [other experiment notebooks]
├── agenv/                      # Python virtual environment
├── .env                        # Environment variables (create this)
└── README.md                   # Project documentation
```

## ⚡ Quick Start

1. **Clone the repository and navigate to the project directory**
   ```bash
   git clone https://github.com/tarunk42/ReAct-Agents-Examples.git
   cd ReAct-Agents-Examples
   ```

2. **Set up the Python virtual environment**
   ```bash
   source agenv/bin/activate
   ```

3. **Configure API keys** (see [API Keys Setup](#-api-keys-setup))

4. **Run the main agent**
   ```bash
   cd react_agent
   python main.py
   ```

## 🔧 Installation

### Prerequisites
- Python 3.13 or higher
- Virtual environment (already created as `agenv/`)

### Setup Steps

1. **Activate virtual environment**
   ```bash
   source agenv/bin/activate
   ```

2. **Install dependencies** (if needed)
   ```bash
   pip install langchain langchain-openai langchain-community langgraph python-dotenv requests aiohttp yfinance
   ```

3. **Verify installation**
   ```bash
   python -c "import langchain_core, langgraph; print('✅ Dependencies installed successfully')"
   ```

## 🔑 API Keys Setup

Create a `.env` file in the project root with your API keys:

```env
# OpenAI API Key (required)
OPENAI_API_KEY=your_openai_api_key_here

# OpenWeather API Key (required for weather tool)
OPEN_WEATHER_API_KEY=your_openweather_api_key_here

# Serper API Key (required for search tool)
SERPER_API_KEY=your_serper_api_key_here

# Financial Modeling Prep API Key (optional, for enhanced financial data)
FMP_API_KEY=your_fmp_api_key_here
```

### Getting API Keys

1. **OpenAI**: [platform.openai.com/api-keys](https://platform.openai.com/api-keys)
2. **OpenWeather**: [openweathermap.org/api](https://openweathermap.org/api)
3. **Serper**: [serper.dev](https://serper.dev)
4. **Financial Modeling Prep**: [financialmodelingprep.com](https://financialmodelingprep.com)

## 🎯 Usage

### Running the Main Agent

```python
from react_agent.main import agent

# Example query
response = agent.invoke({
    "messages": [
        {"role": "user", "content": "What's the weather in London and what's today's date?"}
    ]
})

print(response)
```

### Using Individual Tools

```python
from react_agent.weather_tool import WeatherTool
from react_agent.current_date_tool import CurrentDateTool

# Weather tool
weather = WeatherTool(api_key="your_openweather_key")
result = weather._run("London")
print(result)

# Date tool
date_tool = CurrentDateTool()
result = date_tool._run()
print(result)
```

### Jupyter Notebook Experiments

```bash
# Launch Jupyter Lab
jupyter lab

# Open any notebook from the notebooks/ directory
# Start experimenting with different agent configurations
```

## 📚 Notebooks

The project includes comprehensive Jupyter notebooks for learning and experimentation:

| Notebook | Description | Key Features |
|----------|-------------|--------------|
| `ReAct_agent.ipynb` | Basic ReAct agent implementation | Weather tool, Ollama integration |
| `Langchain_agents.ipynb` | LangChain fundamentals | Tool binding, agent types |
| `Finance_agent.ipynb` | Financial data agents | yfinance, CoinGecko integration |
| `weather_agent.ipynb` | Weather-focused agents | Multiple weather APIs |
| `Langchain_cot.ipynb` | Chain-of-Thought reasoning | Advanced prompting techniques |

### Running Notebooks

```bash
# Activate environment
source agenv/bin/activate

# Start Jupyter Lab
jupyter lab

# Navigate to notebooks/ directory and open desired notebook
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines

- Follow PEP 8 style guidelines
- Add docstrings to all functions and classes
- Include type hints where possible
- Test your changes thoroughly
- Update documentation as needed

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

<div align="center">

**Built using LangChain and LangGraph**

⭐ Star this repo if you find it helpful!

</div></content>
<parameter name="filePath">/Users/tarunkashyap/Desktop/llm_agent_example/README.md
