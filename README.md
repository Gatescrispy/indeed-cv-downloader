# Indeed CV Downloader 🚀

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://github.com/Gatescrispy/indeed-cv-downloader/graphs/commit-activity)

Professional Indeed CV Bulk Downloader - Automated extraction and download of all candidate profiles and CVs from Indeed employer pages with advanced anti-bot evasion and robust pagination handling.

## ✨ Features

- **🎯 Complete Extraction**: Downloads ALL candidate CVs from Indeed employer pages (100% coverage tested)
- **🔄 Smart Pagination**: Intelligent navigation through multiple pages with robust error handling
- **🛡️ Anti-Bot Evasion**: Advanced stealth techniques to bypass Cloudflare and Indeed protections
- **📄 Multiple Download Methods**: Direct downloads, blob extraction, and embedded PDF handling
- **🚫 Deduplication**: Automatic removal of duplicate candidates across pages
- **📊 Detailed Logging**: Comprehensive logs with progress tracking and error reporting
- **⚡ Resume Support**: Continue interrupted downloads from where you left off
- **🔧 Configurable**: Flexible CLI options and configuration files

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Chrome browser installed
- Indeed employer account with access to candidate pages

### Installation

```bash
# Clone the repository
git clone https://github.com/Gatescrispy/indeed-cv-downloader.git
cd indeed-cv-downloader

# Install dependencies
pip install -r requirements.txt

# Run the downloader
python indeed_cv_downloader.py --target 100
```

## 📋 Usage

### Basic Usage

```bash
# Download all available CVs
python indeed_cv_downloader.py

# Download specific number of CVs
python indeed_cv_downloader.py --target 50

# Run in headless mode
python indeed_cv_downloader.py --headless

# Custom download directory
python indeed_cv_downloader.py --download-dir "my_cvs"
```

## 🔧 Configuration

### Command Line Options

| Option | Description | Default |
|--------|-------------|---------|
| `--target` | Maximum number of candidates to process | 112 |
| `--headless` | Run browser in headless mode | False |
| `--download-dir` | Directory for downloaded CVs | cv_downloads |
| `--max-pages` | Maximum pages to process | 10 |
| `--delay-min` | Minimum delay between candidates (seconds) | 2 |
| `--delay-max` | Maximum delay between candidates (seconds) | 5 |

## 📊 Results

After successful execution, you'll get:

- **Downloaded CVs**: All PDF files in your specified directory
- **Detailed Logs**: Complete execution log with timestamps
- **Statistics Report**: Summary of extraction results

### Example Output

```
🎉 EXTRACTION COMPLÈTE INDEED CV - TERMINÉE
🎯 Objectif: 112 candidats
👥 Candidats uniques traités: 112
📄 Pages parcourues: 6
✅ CV téléchargés: 112
📊 Couverture: 100.0% (112/112)
📊 Taux de succès: 100.0%
🎉 MISSION ACCOMPLIE - TOUS LES CANDIDATS TRAITÉS !
```

## 🛠️ Technical Details

### Architecture

- **Selenium WebDriver**: Browser automation with undetected-chromedriver
- **Smart Navigation**: Distinguishes between list pagination and profile navigation
- **Error Recovery**: Automatic retry logic with exponential backoff
- **Memory Efficient**: Processes candidates in batches to minimize memory usage

### Anti-Detection Features

- **Stealth Mode**: Undetected Chrome driver with custom options
- **Human Simulation**: Random delays and realistic browsing patterns
- **Session Management**: Persistent cookies and headers

## 🔒 Legal & Ethical Considerations

⚠️ **Important Notice**: This tool is designed for legitimate recruitment purposes only.

- **Terms of Service**: Ensure compliance with Indeed's Terms of Service
- **Rate Limiting**: Built-in delays to respect server resources
- **Data Privacy**: Handle downloaded CVs according to GDPR/privacy laws
- **Professional Use**: Intended for authorized HR and recruitment activities

## 🤝 Contributing

Contributions are welcome! Please read our Contributing Guidelines first.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

- **Issues**: [GitHub Issues](https://github.com/Gatescrispy/indeed-cv-downloader/issues)
- **Discussions**: [GitHub Discussions](https://github.com/Gatescrispy/indeed-cv-downloader/discussions)

---

**⭐ If this project helped you, please give it a star!**