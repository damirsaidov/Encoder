# 🔐 ENCODER - Extension Intelligence System

<div align="center">

![Version](https://img.shields.io/badge/version-2.1.4-brightgreen)
![Build](https://img.shields.io/badge/build-stable--x64-blue)
![Python](https://img.shields.io/badge/python-3.6%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Platform](https://img.shields.io/badge/platform-linux%20%7C%20windows%20%7C%20macos-lightgrey)

**A professional-grade terminal tool for developers to instantly decode file extensions, protocols, acronyms, and technical abbreviations.**

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Database](#-database) • [Contributing](#-contributing)

</div>

---

## 📋 Overview

**ENCODER** is a lightweight, blazing-fast command-line utility designed for developers, system administrators, and tech professionals who need instant access to technical acronym definitions. No more context-switching to search engines—get immediate answers right in your terminal.

With **300+ entries** spanning programming languages, network protocols, file formats, cloud services, security standards, and development methodologies, ENCODER serves as your comprehensive technical reference guide.

## ✨ Features

- **🔍 Interactive Search Mode** - Stay in search mode and query multiple extensions without returning to the menu
- **📊 Comprehensive Database** - 300+ technical acronyms, file extensions, and protocols
- **⚡ Lightning Fast** - Instant lookups with smart fuzzy matching and suggestions
- **🎨 Professional UI** - Clean, minimalist terminal interface with color-coded output
- **📈 Statistics Dashboard** - View database metrics and distribution analytics
- **🌐 Cross-Platform** - Works seamlessly on Linux, macOS, and Windows
- **💾 Zero Dependencies** - Pure Python implementation, no external libraries required
- **🔧 Developer-Friendly** - Easy to extend with new entries

## 🚀 Installation

### Prerequisites
- Python 3.6 or higher

### Quick Start
```bash
# Clone the repository
git clone https://github.com/damirsaidov/Encoder.git

# Navigate to directory
cd Encoder

# Run the tool
python main.py
```

### Make it Global (Linux/macOS)
```bash
# Make executable
chmod +x main.py

# Create symbolic link
sudo ln -s $(pwd)/main.py /usr/local/bin/encoder

# Run from anywhere
encoder
```

### Windows Setup
```batch
# Add script directory to PATH or create batch file
echo @python "%~dp0main.py" %* > encoder.bat
# Move encoder.bat to a directory in your PATH
```

## 📖 Usage

### Launch ENCODER
```bash
python main.py
```

### Main Menu
```
┌─────────────────────────────────────────────────────────────────────────┐
│ [1] Search extensions         [2] View database                        │
│ [3] Statistics                [0] Exit                                  │
└─────────────────────────────────────────────────────────────────────────┘
```

### Search Mode (Option 1)
Enter search mode and type any extension or acronym:
```bash
ENCODER:search$ gif
[12:34:56.789] [MATCH] GIF → Graphics Interchange Format

ENCODER:search$ api
[12:34:57.123] [MATCH] API → Application Programming Interface

ENCODER:search$ xyz
[12:34:58.456] [NULL] Extension not found in database
[12:34:58.457] [HINT] Similar: XML, XLS, XLSX

ENCODER:search$ back
[12:34:59.000] Exiting search mode
```

Type `back`, `exit`, `return`, or `q` to return to main menu.

### View Database (Option 2)
Display all 300+ entries in alphabetical order:
```
EXTENSION      │ DEFINITION
───────────────────────────────────────────────────────────────────────────
2FA            │ Two-Factor Authentication
AAC            │ Advanced Audio Coding
AES            │ Advanced Encryption Standard
AI             │ Artificial Intelligence
AJAX           │ Asynchronous JavaScript and XML
...
ZIP            │ ZIP Archive
```

### Statistics (Option 3)
Get insights into the database:
```
SYSTEM STATISTICS
───────────────────────────────────────────────────────────────────────────
  Database size:      300 entries
  Version:            2.1.4
  Build:              stable-x64
  Session started:    2025-02-10 12:34:56

  CODE LENGTH DISTRIBUTION
  1 chars    8  ██
  2 chars   45  ███████████████
  3 chars   89  ██████████████████████████████
  4 chars   67  ██████████████████████
  5 chars   34  ███████████
  6+ chars  57  ███████████████████
```

## 📚 Database Categories

ENCODER covers **10 major categories**:

| Category | Examples | Count |
|----------|----------|-------|
| **Programming Languages** | Python, JavaScript, Rust, Go, Swift, Kotlin | 30+ |
| **File Formats** | PDF, DOCX, MP4, PNG, ZIP, GIF | 50+ |
| **Network Protocols** | HTTP, SSH, FTP, DNS, TCP/IP, SMTP | 40+ |
| **Cloud & DevOps** | AWS, Docker, Kubernetes, Terraform, Jenkins | 25+ |
| **Security & Crypto** | SSL, AES, JWT, OAuth, 2FA, VPN | 30+ |
| **Hardware** | CPU, GPU, RAM, SSD, USB, HDMI | 20+ |
| **Web Technologies** | HTML5, React, Vue, Angular, REST, AJAX | 35+ |
| **Databases** | SQL, MongoDB, Redis, PostgreSQL, MySQL | 15+ |
| **Development Tools** | Git, NPM, Webpack, Jenkins, Maven | 25+ |
| **AI & Data Science** | ML, TensorFlow, PyTorch, NLP, CNN | 20+ |

## 🎯 Use Cases

- **Quick Reference** - Instantly look up unfamiliar acronyms while coding
- **Learning Tool** - Discover what technologies and protocols mean
- **Documentation** - Verify correct expansions for technical writing
- **Team Onboarding** - Help new developers understand tech stack terminology
- **System Administration** - Decode system logs and error messages
- **Code Reviews** - Understand file extensions in pull requests
- **Study Aid** - Learn technical terminology for certifications

## 🛠️ Customization

### Adding New Entries
Edit the `EXTENSIONS` dictionary in `main.py`:
```python
EXTENSIONS = {
    # Add your custom entries here
    "NEWTECH": "New Technology Definition",
    "CUSTOM": "Custom Acronym Meaning",
    ...
}
```

After adding entries, the statistics will automatically update!

## 🤝 Contributing

Contributions are welcome! Help expand the database by adding new entries.

### How to Contribute
1. **Fork** the repository
2. **Add entries** to the `EXTENSIONS` dictionary in `main.py`
3. **Test** your additions
4. **Submit** a pull request

### Contribution Guidelines
- ✅ **Accuracy** - Verify definitions from official sources
- ✅ **Consistency** - Follow existing formatting (UPPERCASE keys)
- ✅ **Relevance** - Add developer/tech-focused acronyms
- ✅ **No Duplicates** - Check existing entries first
- ✅ **Alphabetical** - Keep categories organized

### Entry Format
```python
"ACRONYM": "Full Definition or Meaning"
```

## 📝 Roadmap

- [ ] Export search results to file
- [ ] Category filtering (show only protocols, languages, etc.)
- [ ] Custom user dictionaries
- [ ] JSON import/export for easy sharing
- [ ] Advanced fuzzy search
- [ ] Search history
- [ ] Multi-language support
- [ ] Web API version

## ❓ FAQ

**Q: Can I use this offline?**  
A: Yes! ENCODER works completely offline with zero dependencies.

**Q: How do I update the database?**  
A: Simply pull the latest changes with `git pull` or edit `main.py` directly.

**Q: Does it work on Windows?**  
A: Absolutely! Works on Windows, Linux, and macOS.

**Q: Can I add my own entries?**  
A: Yes! Edit the `EXTENSIONS` dictionary in `main.py`.

## 🐛 Bug Reports

Found a bug? [Open an issue](https://github.com/damirsaidov/Encoder/issues)

## 📄 License

This project is licensed under the MIT License - free to use, modify, and distribute.

## 👤 Author

**Damir Saidov**
- GitHub: [@damirsaidov](https://github.com/damirsaidov)
- Repository: [Encoder](https://github.com/damirsaidov/Encoder)

## 🌟 Show Your Support

Give a ⭐️ if this project helped you!

## 📸 Screenshots

### Banner & Initialization
```
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃                                                                     ┃
┃  ███████╗███╗   ██╗ ██████╗ ██████╗ ██████╗ ███████╗██████╗         ┃
┃  ██╔════╝████╗  ██║██╔════╝██╔═══██╗██╔══██╗██╔════╝██╔══██╗        ┃
┃  █████╗  ██╔██╗ ██║██║     ██║   ██║██║  ██║█████╗  ██████╔╝        ┃
┃  ██╔══╝  ██║╚██╗██║██║     ██║   ██║██║  ██║██╔══╝  ██╔══██╗        ┃
┃  ███████╗██║ ╚████║╚██████╗╚██████╔╝██████╔╝███████╗██║  ██║        ┃
┃  ╚══════╝╚═╝  ╚═══╝ ╚═════╝ ╚═════╝ ╚═════╝ ╚══════╝╚═╝  ╚═╝        ┃
┃                                                                     ┃
┃                   Extension Intelligence System                     ┃
┃                      version 2.1.4      build: stable-x64           ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

[12:34:56.123] >>> Mounting database...
[12:34:56.234] >>> Verifying integrity...
[12:34:56.345] >>> Loading 300 entries...
[12:34:56.456] >>> Establishing session...
[12:34:56.567] [OK] System ready
```

### Search Example
```
ENCODER:search$ json
[12:35:01.234] [MATCH] JSON → JavaScript Object Notation

ENCODER:search$ docker
[12:35:05.678] [MATCH] DOCKER → Docker Container

ENCODER:search$ unknown
[12:35:10.111] [NULL] Extension not found in database
[12:35:10.112] [HINT] Similar: NGINX, NODE, NPM
```

---

<div align="center">

**Made with ❤️ for developers worldwide**

[Report Bug](https://github.com/damirsaidov/Encoder/issues) • [Request Feature](https://github.com/damirsaidov/Encoder/issues) • [Contribute](https://github.com/damirsaidov/Encoder/pulls)

</div>
```

---

## 📋 GitHub Repository Description

**For your GitHub repo description field:**
```
🔐 Professional terminal tool for instantly decoding 300+ technical acronyms, file extensions, and protocols. Lightning-fast lookups for developers and sysadmins. Zero dependencies. Cross-platform.
```

**Topics/Tags to add:**
```
terminal
cli
developer-tools
python
reference
acronyms
file-extensions
cybersecurity
devops
sysadmin
productivity
command-line
technical-reference
networking
programming