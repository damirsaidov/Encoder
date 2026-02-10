import os
import time
import sys
from datetime import datetime
EXTENSIONS = {
    "PY": "Python", "JS": "JavaScript", "CPP": "C++", "CS": "C#", 
    "R": "Rust", "TS": "TypeScript", "C": "C", "JSX": "React", 
    "TSX": "React", "GO": "Go", "RB": "Ruby", "KT": "Kotlin", 
    "SWIFT": "Swift", "PHP": "PHP", "JAVA": "Java", "SCALA": "Scala",
    "PERL": "Perl", "LUA": "Lua", "DART": "Dart", "ELIXIR": "Elixir",
    "HASKELL": "Haskell", "CLOJURE": "Clojure", "GROOVY": "Groovy",
    "F#": "F Sharp", "VB": "Visual Basic", "OBJC": "Objective-C",
    "ASM": "Assembly", "FORTRAN": "Formula Translation", "COBOL": "Common Business-Oriented Language",
    "JULIA": "Julia", "NIM": "Nim", "ZIG": "Zig", "V": "V Language",    
    "HTML": "HyperText Markup Language", "CSS": "Cascading Style Sheets", 
    "XML": "eXtensible Markup Language", "JSON": "JavaScript Object Notation",
    "YAML": "YAML Ain't Markup Language", "MD": "Markdown", "TOML": "Tom's Obvious Minimal Language",
    "CSV": "Comma-Separated Values", "TSV": "Tab-Separated Values", "INI": "Initialization File",
    "LATEX": "LaTeX Document", "TEX": "TeX Document", "RST": "reStructuredText",    
    "SQL": "Structured Query Language", "NOSQL": "Not Only SQL", "MYSQL": "MySQL Database",
    "PSQL": "PostgreSQL", "MSSQL": "Microsoft SQL Server", "MONGODB": "MongoDB Database",
    "REDIS": "Remote Dictionary Server", "SQLITE": "SQLite Database", "GRAPHQL": "Graph Query Language",
    "CASSANDRA": "Apache Cassandra", "ORACLE": "Oracle Database", "DB2": "IBM DB2",    
    "GIF": "Graphics Interchange Format", "PNG": "Portable Network Graphics", 
    "JPG": "Joint Photographic Experts Group", "JPEG": "Joint Photographic Experts Group",
    "SVG": "Scalable Vector Graphics", "WEBP": "Web Picture Format", "BMP": "Bitmap Image",
    "TIFF": "Tagged Image File Format", "ICO": "Icon File", "RAW": "Raw Image Format",
    "PSD": "Photoshop Document", "AI": "Adobe Illustrator", "EPS": "Encapsulated PostScript",
    "HEIC": "High Efficiency Image Container", "AVIF": "AV1 Image File Format",    
    "MP4": "MPEG-4 Part 14", "MP3": "MPEG Audio Layer III", "WAV": "Waveform Audio File",
    "AVI": "Audio Video Interleave", "MOV": "QuickTime Movie", "WMV": "Windows Media Video",
    "FLV": "Flash Video", "MKV": "Matroska Video", "WEBM": "Web Media",
    "M4A": "MPEG-4 Audio", "AAC": "Advanced Audio Coding", "FLAC": "Free Lossless Audio Codec",
    "OGG": "Ogg Vorbis Audio", "OPUS": "Opus Audio Codec", "M4V": "MPEG-4 Video",
    "3GP": "3rd Generation Partnership Project", "TS": "Transport Stream",    
    "ZIP": "ZIP Archive", "RAR": "Roshal Archive", "7Z": "7-Zip Archive",
    "TAR": "Tape Archive", "GZ": "GNU Zip", "BZ2": "Bzip2 Compressed",
    "XZ": "XZ Compressed", "ISO": "Disk Image", "DMG": "Apple Disk Image",
    "CAB": "Cabinet Archive", "JAR": "Java Archive", "APK": "Android Package",    
    "EXE": "Executable", "DLL": "Dynamic Link Library", "SYS": "System File",
    "BAT": "Batch File", "SH": "Shell Script", "BASH": "Bourne Again Shell",
    "CMD": "Command Script", "PS1": "PowerShell Script", "MSI": "Microsoft Installer",
    "APP": "Application Bundle", "DEB": "Debian Package", "RPM": "Red Hat Package Manager",
    "BIN": "Binary File", "SO": "Shared Object", "DYLIB": "Dynamic Library",    
    "PDF": "Portable Document Format", "DOC": "Microsoft Word Document", 
    "DOCX": "Office Open XML Document", "XLS": "Microsoft Excel Spreadsheet",
    "XLSX": "Office Open XML Spreadsheet", "PPT": "Microsoft PowerPoint Presentation",
    "PPTX": "Office Open XML Presentation", "ODT": "OpenDocument Text",
    "ODS": "OpenDocument Spreadsheet", "ODP": "OpenDocument Presentation",
    "RTF": "Rich Text Format", "TXT": "Plain Text", "LOG": "Log File",
    "EPUB": "Electronic Publication", "MOBI": "Mobipocket eBook",    
    "IP": "Internet Protocol", "DNS": "Domain Name System", "HTTP": "Hypertext Transfer Protocol",
    "HTTPS": "HTTP Secure", "FTP": "File Transfer Protocol", "SFTP": "Secure File Transfer Protocol",
    "SSH": "Secure Shell", "SSL": "Secure Sockets Layer", "TLS": "Transport Layer Security",
    "TCP": "Transmission Control Protocol", "UDP": "User Datagram Protocol",
    "SMTP": "Simple Mail Transfer Protocol", "IMAP": "Internet Message Access Protocol",
    "POP3": "Post Office Protocol 3", "DHCP": "Dynamic Host Configuration Protocol",
    "ICMP": "Internet Control Message Protocol", "ARP": "Address Resolution Protocol",
    "NAT": "Network Address Translation", "BGP": "Border Gateway Protocol",
    "OSPF": "Open Shortest Path First", "RIP": "Routing Information Protocol",
    "SNMP": "Simple Network Management Protocol", "NTP": "Network Time Protocol",
    "LDAP": "Lightweight Directory Access Protocol", "SOAP": "Simple Object Access Protocol",
    "REST": "Representational State Transfer", "GRPC": "gRPC Remote Procedure Call",
    "MQTT": "Message Queuing Telemetry Transport", "WEBSOCKET": "WebSocket Protocol",    
    "CPU": "Central Processing Unit", "GPU": "Graphics Processing Unit",
    "RAM": "Random Access Memory", "ROM": "Read-Only Memory", "SSD": "Solid State Drive",
    "HDD": "Hard Disk Drive", "USB": "Universal Serial Bus", "HDMI": "High-Definition Multimedia Interface",
    "VGA": "Video Graphics Array", "DVI": "Digital Visual Interface", "NIC": "Network Interface Card",
    "PSU": "Power Supply Unit", "BIOS": "Basic Input/Output System", "UEFI": "Unified Extensible Firmware Interface",
    "PCB": "Printed Circuit Board", "LED": "Light Emitting Diode", "LCD": "Liquid Crystal Display",
    "OLED": "Organic LED", "SATA": "Serial Advanced Technology Attachment",
    "NVME": "Non-Volatile Memory Express", "PCIE": "Peripheral Component Interconnect Express",    
    "API": "Application Programming Interface", "SDK": "Software Development Kit",
    "IDE": "Integrated Development Environment", "GUI": "Graphical User Interface",
    "CLI": "Command Line Interface", "OS": "Operating System", "VM": "Virtual Machine",
    "DOCKER": "Docker Container", "K8S": "Kubernetes", "CI": "Continuous Integration",
    "CD": "Continuous Deployment", "DEVOPS": "Development Operations",
    "AGILE": "Agile Methodology", "SCRUM": "Scrum Framework", "JIRA": "Jira Software",
    "GIT": "Git Version Control", "SVN": "Apache Subversion", "CVS": "Concurrent Versions System",
    "NPM": "Node Package Manager", "YARN": "Yet Another Resource Negotiator",
    "PIP": "Pip Installs Packages", "GRADLE": "Gradle Build Tool", "MAVEN": "Apache Maven",
    "WEBPACK": "Webpack Module Bundler", "BABEL": "Babel JavaScript Compiler",    
    "URL": "Uniform Resource Locator", "URI": "Uniform Resource Identifier",
    "HTML5": "HyperText Markup Language 5", "CSS3": "Cascading Style Sheets 3",
    "AJAX": "Asynchronous JavaScript and XML", "DOM": "Document Object Model",
    "SPA": "Single Page Application", "PWA": "Progressive Web Application",
    "SEO": "Search Engine Optimization", "CDN": "Content Delivery Network",
    "CMS": "Content Management System", "SASS": "Syntactically Awesome Style Sheets",
    "LESS": "Leaner Style Sheets", "BOOTSTRAP": "Bootstrap Framework",
    "JQUERY": "jQuery Library", "REACT": "React Library", "VUE": "Vue.js Framework",
    "ANGULAR": "Angular Framework", "NODE": "Node.js Runtime", "DENO": "Deno Runtime",
    "EXPRESS": "Express.js Framework", "DJANGO": "Django Framework", "FLASK": "Flask Framework",
    "LARAVEL": "Laravel Framework", "RAILS": "Ruby on Rails", "SPRING": "Spring Framework",    
    "VPN": "Virtual Private Network", "AES": "Advanced Encryption Standard",
    "RSA": "Rivest-Shamir-Adleman", "SHA": "Secure Hash Algorithm", "MD5": "Message Digest 5",
    "2FA": "Two-Factor Authentication", "MFA": "Multi-Factor Authentication",
    "JWT": "JSON Web Token", "OAuth": "Open Authorization", "SAML": "Security Assertion Markup Language",
    "CAPTCHA": "Completely Automated Public Turing test", "DDOS": "Distributed Denial of Service",
    "XSS": "Cross-Site Scripting", "CSRF": "Cross-Site Request Forgery",
    "SQL INJECTION": "SQL Injection Attack", "MITM": "Man in the Middle",
    "FIREWALL": "Network Firewall", "IDS": "Intrusion Detection System",
    "IPS": "Intrusion Prevention System", "SIEM": "Security Information and Event Management",
    "PKI": "Public Key Infrastructure", "CERT": "Certificate Authority Certificate",    
    "AWS": "Amazon Web Services", "GCP": "Google Cloud Platform", "AZURE": "Microsoft Azure",
    "SAAS": "Software as a Service", "PAAS": "Platform as a Service", "IAAS": "Infrastructure as a Service",
    "EC2": "Elastic Compute Cloud", "S3": "Simple Storage Service", "RDS": "Relational Database Service",
    "LAMBDA": "AWS Lambda", "CLOUDFRONT": "Amazon CloudFront", "KUBERNETES": "Kubernetes Orchestration",
    "TERRAFORM": "Terraform Infrastructure as Code", "ANSIBLE": "Ansible Automation",
    "VAGRANT": "Vagrant Virtual Environment", "JENKINS": "Jenkins Automation Server",    
    "AI": "Artificial Intelligence", "ML": "Machine Learning", "DL": "Deep Learning",
    "NLP": "Natural Language Processing", "CNN": "Convolutional Neural Network",
    "RNN": "Recurrent Neural Network", "GAN": "Generative Adversarial Network",
    "ETL": "Extract Transform Load", "BI": "Business Intelligence", "OLAP": "Online Analytical Processing",
    "HADOOP": "Apache Hadoop", "SPARK": "Apache Spark", "KAFKA": "Apache Kafka",
    "PANDAS": "Pandas Data Analysis", "NUMPY": "Numerical Python", "SCIPY": "Scientific Python",
    "TENSORFLOW": "TensorFlow Framework", "PYTORCH": "PyTorch Framework", "KERAS": "Keras API",    
    "LAN": "Local Area Network", "WAN": "Wide Area Network", "WLAN": "Wireless Local Area Network",
    "VLAN": "Virtual LAN", "MAC": "Media Access Control", "ISP": "Internet Service Provider",
    "DNS": "Domain Name System", "TLD": "Top-Level Domain", "FQDN": "Fully Qualified Domain Name",
    "MIME": "Multipurpose Internet Mail Extensions", "ASCII": "American Standard Code for Information Interchange",
    "UTF8": "8-bit Unicode Transformation Format", "REGEX": "Regular Expression",
    "CRUD": "Create Read Update Delete", "ACID": "Atomicity Consistency Isolation Durability",
    "BASE": "Basically Available Soft state Eventual consistency", "ORM": "Object-Relational Mapping",
    "MVC": "Model View Controller", "MVVM": "Model View ViewModel", "MVP": "Model View Presenter",
    "SOLID": "Single Responsibility Open-Closed Liskov Substitution Interface Segregation Dependency Inversion",
    "DRY": "Don't Repeat Yourself", "KISS": "Keep It Simple Stupid", "YAGNI": "You Aren't Gonna Need It"
}

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def timestamp():
    return datetime.now().strftime("%H:%M:%S.%f")[:-3]

VERSION = "2.1.4"
BUILD = "stable-x64"

def banner():
    print("""
\033[38;5;46m┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃                                                                        ┃
┃   ███████╗███╗   ██╗ ██████╗ ██████╗ ██████╗ ███████╗██████╗           ┃
┃   ██╔════╝████╗  ██║██╔════╝██╔═══██╗██╔══██╗██╔════╝██╔══██╗          ┃
┃   █████╗  ██╔██╗ ██║██║     ██║   ██║██║  ██║█████╗  ██████╔╝          ┃
┃   ██╔══╝  ██║╚██╗██║██║     ██║   ██║██║  ██║██╔══╝  ██╔══██╗          ┃
┃   ███████╗██║ ╚████║╚██████╗╚██████╔╝██████╔╝███████╗██║  ██║          ┃
┃   ╚══════╝╚═╝  ╚═══╝ ╚═════╝ ╚═════╝ ╚═════╝ ╚══════╝╚═╝  ╚═╝          ┃
┃                                                                        ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛\033[0m
""".format(VERSION, BUILD))

def init():
    stages = [
        ("Mounting database", 0.15),
        ("Verifying integrity", 0.12),
        ("Loading {} entries".format(len(EXTENSIONS)), 0.10),
        ("Establishing session", 0.08)
    ]
    
    for msg, delay in stages:
        sys.stdout.write(f"\r\033[38;5;240m[{timestamp()}]\033[0m \033[38;5;33m>>>\033[0m {msg}...")
        sys.stdout.flush()
        time.sleep(delay)
    
    print(f"\r\033[38;5;240m[{timestamp()}]\033[0m \033[38;5;46m[OK]\033[0m System ready                              ")
    time.sleep(0.3)

def search_mode():
    print(f"\n\033[38;5;240m[{timestamp()}]\033[0m \033[38;5;226mSearch mode active\033[0m - type extension codes (type 'back' to return)\n")
    
    while True:
        query = input("\033[38;5;46mENCODER\033[0m:\033[38;5;33msearch\033[0m$ ").strip()
        
        if not query:
            continue
        
        if query.lower() in ['back', 'exit', 'return', 'q']:
            print(f"\033[38;5;240m[{timestamp()}]\033[0m Exiting search mode\n")
            break
        
        query_upper = query.upper()
        
        if query_upper in EXTENSIONS:
            print(f"\033[38;5;240m[{timestamp()}]\033[0m \033[38;5;46m[MATCH]\033[0m \033[1m{query_upper}\033[0m → {EXTENSIONS[query_upper]}")
        else:
            print(f"\033[38;5;240m[{timestamp()}]\033[0m \033[38;5;196m[NULL]\033[0m Extension not found in database")
            
            similar = [k for k in EXTENSIONS.keys() if query_upper in k or k in query_upper]
            if similar:
                print(f"\033[38;5;240m[{timestamp()}]\033[0m \033[38;5;214m[HINT]\033[0m Similar: {', '.join(similar[:5])}")

def list_database():
    print(f"\n\033[38;5;240m[{timestamp()}]\033[0m Dumping database contents...\n")
    time.sleep(0.2)
    
    print(f"\033[1m{'EXTENSION':<14} {'DEFINITION'}\033[0m")
    print("\033[38;5;240m" + "─" * 75 + "\033[0m")
    
    for code, definition in sorted(EXTENSIONS.items()):
        print(f"\033[38;5;46m{code:<14}\033[0m {definition}")
    
    print("\033[38;5;240m" + "─" * 75 + "\033[0m")
    print(f"\033[38;5;240m[{timestamp()}]\033[0m Database entries: \033[1m{len(EXTENSIONS)}\033[0m\n")
    input("\033[38;5;240mPress ENTER to continue...\033[0m")

def stats():
    print(f"\n\033[38;5;240m[{timestamp()}]\033[0m Generating statistics...\n")
    time.sleep(0.15)
    
    categories = {}
    for code in EXTENSIONS.keys():
        length = len(code)
        categories[length] = categories.get(length, 0) + 1
    
    print(f"\033[1mSYSTEM STATISTICS\033[0m")
    print("\033[38;5;240m" + "─" * 75 + "\033[0m")
    print(f"  Database size:      \033[38;5;46m{len(EXTENSIONS)}\033[0m entries")
    print(f"  Version:            \033[38;5;33m{VERSION}\033[0m")
    print(f"  Build:              \033[38;5;33m{BUILD}\033[0m")
    print(f"  Session started:    \033[38;5;240m{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\033[0m")
    
    print(f"\n\033[1m  CODE LENGTH DISTRIBUTION\033[0m")
    for length in sorted(categories.keys()):
        bar = "\033[38;5;46m█\033[0m" * (categories[length] // 3)
        print(f"  {length} chars  {categories[length]:>3}  {bar}")
    
    print("\033[38;5;240m" + "─" * 75 + "\033[0m\n")
    input("\033[38;5;240mPress ENTER to continue...\033[0m")

def menu():
    print(f"\n\033[38;5;240m┌{'─' * 73}┐")
    print(f"│ \033[1;38;5;46m[1]\033[0m Search extensions         \033[1;38;5;46m[2]\033[0m View database              \033[38;5;240m│")
    print(f"│ \033[1;38;5;46m[3]\033[0m Statistics                \033[1;38;5;196m[0]\033[0m Exit                       \033[38;5;240m│")
    print(f"└{'─' * 73}┘\033[0m\n")

def main():
    clear()
    banner()
    init()
    
    while True:
        menu()
        choice = input("\033[38;5;46mENCODER\033[0m:\033[38;5;33mroot\033[0m$ ").strip()
        
        if choice == "1":
            search_mode()
        elif choice == "2":
            list_database()
            clear()
            banner()
        elif choice == "3":
            stats()
            clear()
            banner()
        elif choice == "0" or choice.lower() in ["exit", "quit"]:
            print(f"\n\033[38;5;240m[{timestamp()}]\033[0m \033[38;5;196m[TERM]\033[0m Session terminated by user")
            print("\033[38;5;240mShutdown complete.\033[0m\n")
            break
        else:
            print(f"\033[38;5;240m[{timestamp()}]\033[0m \033[38;5;214m[WARN]\033[0m Invalid command: '{choice}'")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n\033[38;5;240m[{timestamp()}]\033[0m \033[38;5;196m[SIGINT]\033[0m Interrupt signal received")
        print("\033[38;5;240mForced shutdown.\033[0m\n")
        sys.exit(0)